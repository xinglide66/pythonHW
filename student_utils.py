def parse_student(line):
    """解析一行 'name,score'，返回字典；非法记录抛出 ValueError。"""
    parts = [p.strip() for p in str(line).split(",")]
    if len(parts) != 2:
        raise ValueError("字段数量必须为 2（name,score）")
    name, score_text = parts
    if not name:
        raise ValueError("姓名不能为空")
    try:
        score = int(score_text)
    except (TypeError, ValueError):
        raise ValueError(f"成绩不是整数: {score_text!r}")
    if not 0 <= score <= 100:
        raise ValueError(f"成绩超出 0~100: {score}")
    return {"name": name, "score": score}
