"""Keep editorial decisions separate from model output so the cut is replayable."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"getfiles/iclr2027"
RUN=ROOT/"tmps/iclr2027/rescreen"
EXCLUDE={
"X9p1kvkC0e":"双臂机器人布料展开，无神经科学实验",
"IUlaBTtAiq":"仅雷达手势识别与理论能耗",
"UlGpm0PjZi":"脉冲网络仅用于文本幻觉检测",
"ho6cqpAPCt":"Transformer 模运算机制，无生物学验证",
"USw9ykuPYE":"通用增量学习，缺少神经机制检验",
"ii0KSHq8DT":"个人视频预测基准，无行为机制研究",
"iECbeo2ucE":"仅以人类评分对照视频问答",
"RvGmPvo58R":"电子鼻与气体羽流，未验证动物嗅觉机制",
"Z7CFYLw8Xa":"单细胞样本未能确认有神经系统来源",
"eZZ1Hqm7Mi":"网格细胞仅为位置编码灵感",
"RJK3xPQTFj":"仅明确心脏成像应用，脑部数据待证",
"2bOu5RxCkD":"通用长度测量，无明确神经实验标本",
"HwUWVjQkXp":"多视角凝视预测，无注意机制验证",
"gA0HpuoG9K":"线性循环网络优化理论，缺少生物学任务",
"y3MPRjDgDg":"脉冲模型仅用于机器人任务",
"KNj6jBJPLF":"摘要笼统提到神经科学，未明确实验对象和任务",
"X14Hkjb4Ud":"步态诊断的神经疾病适用性未核实"}
MOVE={"1lPQ5rtf7r":2,"PgihJ5B0yl":8,"wZj8oLznJK":8,"DiVwmT4kNy":8,
      "GPLFJxsOgP":8,"EZP3iNLKPJ":8,"SFsylGwgkZ":8,"qVSLfPnTVM":4,"zIwd356WGa":4,
      "ORoshkNHjF":8,"mzgHh8GjeF":7}

def main():
    audit=json.loads((RUN/"abstract_audit.json").read_text(encoding="utf8"))
    tags=json.loads((RUN/"title_audit.json").read_text(encoding="utf8"))["tags"]
    raw={x["id"]:x for x in audit["records"]}
    assert (EXCLUDE.keys()|MOVE.keys())<=raw.keys()
    final=[]
    with (DATA/"screening_audit.jsonl").open("w",encoding="utf8") as out:
        for key,tag in tags.items():
            x=raw.get(key)
            decision=dict(id=key,title_tag=tag,abstract_review=x)
            if key in EXCLUDE:
                decision["exclude"]=EXCLUDE[key]
            elif x and x["grade"]!="X":
                entry=dict(x,topic=MOVE.get(key,x["topic"]))
                if key=="mzgHh8GjeF":
                    entry.update(grade="C",reason="网格与位置细胞启发的导航模型，尚缺动物验证")
                final.append(entry)
                decision["final_topic"]=entry["topic"]
            out.write(json.dumps(decision,ensure_ascii=False)+"\n")
    (DATA/"selection.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in final),encoding="utf8")
    print(len(final))

if __name__=="__main__":
    main()
