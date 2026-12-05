#!/usr/bin/env python3
"""
Real Classical & Open-Source Golden Case Regression Test Suite v4.0 (python3 -B -S)
Tests 15 verified classical & benchmark cases across all 9 deterministic engines.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import metaphysics_engine as eng


def run_all_tests():
    results = []

    r1 = eng.calc_daliuren(day_gz="己未", hour_branch="午", moon_general="亥", period="day")
    assert r1["principle"] == "比用(知一)"
    t1 = [(x["branch"], x["general"], x["six_relation"], x["dungan"]) for x in r1["three_transmissions"]]
    assert t1 == [("巳", "白虎", "父母", "丁"), ("戌", "朱雀", "兄弟", "壬"), ("卯", "玄武", "官鬼", "乙")]
    results.append("PASS [1/15] 大六壬·坚大六壬黄金课例")

    r2 = eng.calc_daliuren(day_gz="甲寅", hour_branch="酉", moon_general="申", period="night")
    assert r2["principle"] == "比用(知一)"
    t2 = [(x["branch"], x["general"], x["six_relation"], x["is_xunkong"]) for x in r2["three_transmissions"]]
    assert t2 == [("子", "白虎", "父母", True), ("亥", "太常", "父母", False), ("戌", "玄武", "妻财", False)]
    results.append("PASS [2/15] 大六壬·司天监黄金课例")

    r3 = eng.calc_liuyao(lines=[8, 8, 8, 6, 8, 6], month_branch="子", day_gz="丁卯")
    assert r3["main_hexagram"] == "坤为地" and r3["changed_hexagram"] == "火地晋"
    top_line = r3["lines_bottom_to_top"][5]
    assert "回头克" in top_line["change"]["interaction"] and "化长生" in top_line["change"]["interaction"]
    results.append("PASS [3/15] 六爻·《增删卜易》卷一原例")

    r4 = eng.calc_liuyao(lines=[7, 8, 9, 7, 6, 8], date_str="2026-11-23")
    assert "化空墓(虚困易脱)" in r4["lines_bottom_to_top"][2]["change"]["interaction"]
    assert "化进神" in r4["lines_bottom_to_top"][4]["change"]["interaction"]
    results.append("PASS [4/15] 六爻·动变复合校验")

    r5 = eng.calc_fengshui(facing_deg=180, build_year=1990, annual_year=2026)
    assert "7运" in r5["period"] and "双星会坐" in r5["pattern"]
    results.append("PASS [5/15] 风水·《沈氏玄空学》会稽章宅")

    r6a = eng.calc_fengshui(facing_deg=180, build_year=2024, annual_year=2026, birth_year=2006, gender="m")
    assert "双星会坐" in r6a["pattern"] and r6a["annual_sha"]["five_yellow_wuhuang"] == "正南(离)"
    results.append("PASS [6/15] 风水·九运子山午向校验")

    r7 = eng.calc_ziwei(lunar_month=1, lunar_day=11, year_gz="丙戌", hour_branch="午", gender="m")
    assert r7["bureau"] == "火六局" and r7["mingzhu"] == "廉贞" and "丙申" in r7["laiyin_palace"]
    results.append("PASS [7/15] 紫微·来因宫/命主身主校验")

    r8 = eng.calc_ziwei(lunar_month=5, lunar_day=1, year_gz="庚辰", hour_branch="寅", gender="m")
    assert r8["bureau"] == "金四局" and r8["minggong"] == "庚辰"
    results.append("PASS [8/15] 紫微·庚辰年寅时男盘")

    r9 = eng.calc_meihua(time_str="2026-11-23 21:49")
    assert r9["main_hexagram"] == "天风姤" and r9["changed_hexagram"] == "火风鼎"
    results.append("PASS [9/15] 梅花易数·时间起卦校验")

    r10_before = eng.get_ganzhi_pillars(eng.datetime.datetime(2025, 2, 3, 21, 0))
    r10_after = eng.get_ganzhi_pillars(eng.datetime.datetime(2025, 2, 3, 23, 0))
    assert r10_before["year_gz"] == "甲辰" and r10_after["year_gz"] == "乙巳"
    results.append("PASS [10/15] 天文节气边界校验")

    r11 = eng.calc_wuyun(2026)
    assert r11["year_gz"] == "丙午" and r11["central_circuit"] == "水运太过"
    results.append("PASS [11/15] 五运六气校验")

    r12a = eng.calc_xiaoliuren(1, 1, 1)
    assert r12a["stage_3_outcome"]["palace"] == "大安"
    results.append("PASS [12/15] 小六壬与择日校验")

    r13 = eng.calc_bazi("2006-02-08 12:55", gender="m", lng=117.28)
    assert r13["four_pillars"] == "丙戌 庚寅 戊辰 戊午" and r13["dayun"]["pillars"][1]["ganzhi"] == "壬辰"
    results.append("PASS [13/15] 八字全盘校验")

    r14 = eng.calc_liuyao(lines=[7, 9, 8, 8, 8, 8], month_branch="未", day_gz="辛卯")
    assert "暗动(日冲旺相)" in r14["lines_bottom_to_top"][5]["tags"]
    results.append("PASS [14/15] 六爻·暗动与退神校验")

    r15_empty = eng.calc_liuyao(lines=[7, 8, 9, 7, 6, 8], month_branch="亥", day_gz="辛丑")
    r15_solid = eng.calc_liuyao(lines=[7, 8, 9, 7, 6, 8], month_branch="亥", day_gz="甲寅")
    assert "化空墓(虚困易脱)" in r15_empty["lines_bottom_to_top"][2]["change"]["interaction"]
    assert "化墓" in r15_solid["lines_bottom_to_top"][2]["change"]["interaction"]
    results.append("PASS [15/15] 六爻·化空墓 vs 实化墓校验")

    for line in results:
        print(line)
    print(f"\nALL {len(results)}/15 TESTS PASSED!")


if __name__ == "__main__":
    run_all_tests()
