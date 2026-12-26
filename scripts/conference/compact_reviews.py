"""Keep decisions, meta-reviews and only exceptions to the reviews projection."""
from pathlib import Path
import json

FIELDS = ("paper_summary presentation informativeness soundness critical_strengths "
          "critical_weaknesses questions_for_authors flag_for_ethics_review rating confidence").split()
CONTENT = "to_json(struct_pack(" + ",".join(f"{k}:=r.{k}" for k in FIELDS) + "))"


def compact(db, notes, reviews, dest):
    temp = dest.with_suffix(".pending.parquet")
    query = f"""
    SELECT n.id,n.forum_id,n.kind,n.content,n.modified_at,n.created_at
    FROM read_parquet(?) n LEFT JOIN read_parquet(?) r USING(id,forum_id)
    WHERE n.kind IN ('decision','meta_review') OR
          (n.kind='official_review' AND json(n.content) IS DISTINCT FROM {CONTENT})
    """
    db.sql(query,params=[str(notes),str(reviews)]).write_parquet(str(temp),compression="zstd")
    counts=dict(db.execute("SELECT kind,count(*) FROM read_parquet(?) GROUP BY kind",[str(temp)]).fetchall())
    if not counts.get("decision") or not counts.get("meta_review"):
        raise ValueError("Incomplete decision or meta-review data")
    # Require a one-to-one ID join and byte-equivalent compact JSON for each review.
    original,unique=db.execute("SELECT count(*),count(distinct id) FROM read_parquet(?) WHERE kind='official_review'",[str(notes)]).fetchone()
    total,matched=db.execute(f"""
        SELECT count(*),count(*) FILTER(WHERE json(n.content)=json(coalesce(e.content,{CONTENT})))
        FROM read_parquet(?) r FULL JOIN
        (SELECT * FROM read_parquet(?) WHERE kind='official_review') n USING(id,forum_id)
        LEFT JOIN (SELECT * FROM read_parquet(?) WHERE kind='official_review') e USING(id,forum_id)
    """,[str(reviews),str(notes),str(temp)]).fetchone()
    if not original or not (original==unique==total==matched):
        raise ValueError(f"Review reconciliation failed: {original}, {unique}, {total}, {matched}")
    temp.replace(dest)
    return dict(retained=counts,verified_reviews=matched,original_bytes=notes.stat().st_size,
                compact_bytes=dest.stat().st_size)


def notes_file(run):
    path=run/"decisions_meta.parquet"
    return path if path.exists() else run/"notes.parquet"


def review_rows(db,run,chosen):
    ids=sorted(chosen)
    path=notes_file(run)
    if path.name=="notes.parquet":
        return db.execute("""SELECT forum_id,kind,id,content FROM read_parquet(?)
            WHERE kind in ('official_review','meta_review') AND forum_id IN (SELECT unnest(?))
            ORDER BY forum_id,kind,id""",[str(path),ids]).fetchall()
    return db.execute(f"""
        WITH extra AS (SELECT * FROM read_parquet(?) WHERE forum_id IN (SELECT unnest(?)))
        SELECT forum_id,kind,id,content FROM extra WHERE kind='meta_review'
        UNION ALL
        SELECT r.forum_id,'official_review',r.id,coalesce(e.content,{CONTENT})
        FROM read_parquet(?) r LEFT JOIN extra e USING(id,forum_id)
        WHERE r.forum_id IN (SELECT unnest(?)) ORDER BY 1,2,3
        """,[str(path),ids,str(run/"reviews.parquet"),ids]).fetchall()
