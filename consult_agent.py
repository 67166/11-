# consult_agent.py
# 简易问诊智能体（课程演示版，不能替代医生）

def ask(question):
    """显示问题，并读取用户输入"""
    return input(question).strip()


def start_consultation():
    print("=" * 40)
    print("你好，我是简易问诊助手")
    print("我只能提供初步参考，不能代替医生诊断")
    print("=" * 40)

    name = ask("请输入你的称呼：")
    print(f"\n好的，{name}，我们开始。")

    symptom = ask("你现在主要哪里不舒服？例如头痛、咳嗽、腹痛：")
    duration = ask("这种情况持续多久了？例如 1 天、3 天、一周：")
    fever = ask("有没有发烧？请回答“有”或“没有”：")
    breathing = ask("有没有胸痛、呼吸困难或喘不上气？请回答“有”或“没有”：")
    severe = ask("症状是否非常严重，或者持续加重？请回答“是”或“否”：")

    # 紧急情况判断
    urgent_keywords = ["胸痛", "呼吸困难", "喘不上气", "昏迷", "大出血", "剧烈腹痛"]
    is_urgent = (
        breathing == "有"
        or severe == "是"
        or any(keyword in symptom for keyword in urgent_keywords)
    )

    print("\n" + "=" * 40)
    print("【初步参考】")
    print(f"主要症状：{symptom}")
    print(f"持续时间：{duration}")
    print(f"是否发烧：{fever}")

    if is_urgent:
        print("建议：你的情况存在高危信号，请立即联系老师、家长，")
        print("前往医院急诊，或者拨打 120，不要继续自行观察。")
    elif fever == "有":
        print("建议：可以先测量体温，注意休息和补水，")
        print("尽快到发热门诊或内科就诊。")
    elif "咳嗽" in symptom or "喉咙" in symptom:
        print("建议：注意休息、多喝温水。如果持续超过 3 天或加重，")
        print("到呼吸内科或全科门诊就诊。")
    elif "头痛" in symptom:
        print("建议：先休息，减少看手机。如果出现剧烈头痛、呕吐，")
        print("或者症状突然加重，请尽快就医。")
    elif "肚子" in symptom or "腹痛" in symptom:
        print("建议：暂时清淡饮食。如果疼痛剧烈、持续加重，")
        print("或者伴有呕吐，请尽快到急诊或消化内科就诊。")
    else:
        print("建议：注意休息并观察症状。如果一直不缓解或者加重，")
        print("到全科门诊或对应科室检查。")

    print("=" * 40)
    print("提醒：以上内容仅用于课程演示，不能作为诊断和用药依据。")


# 程序入口
if __name__ == "__main__":
    start_consultation()
