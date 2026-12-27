# 物理组卷与排版

这是一个 Codex 技能，用于高中物理周练、单元卷、期中期末卷和模考的命题、组卷、审卷与暖风版式排版。完整组卷默认交付学生卷、参考答案与评分标准的可编辑 Word 和印刷 PDF，并附 LaTeX/TikZ 源码。配套答题卡同步生成 Word 和 PDF。

- **组卷**。按范围和卷型编制细目表，从学科网组卷网逐题选择母题并组卷，记录母题 ID 或原卷题位、来源和分值。
- **改编**。每题写清母题条件、本卷改动及其对解题的影响。交付教师用逐题台账。缺少可核实题源的题位保留待选。
- **审卷**。先独立解题，再核对参考答案和评分点。重点检查波形与波前、多解分支、碰撞过程、电表分流及读数精度。
- **修订**。改题后同步对应的配图、答案和评分点。已有 LaTeX/TikZ 项目可以沿用原排版出卷。

## 安装到 Codex

把仓库克隆到 Codex 的用户技能目录。

```sh
git clone https://github.com/xingxidong/physics-exam-workflow.git "$HOME/.codex/skills/physics-exam-workflow"
```

如配置过 `CODEX_HOME`，将目标目录改为该目录下的 `skills/physics-exam-workflow`。也可以下载 ZIP，解压后将含有 `SKILL.md` 的目录命名为 `physics-exam-workflow`，放到同一个位置。

## 使用示例

> 用 `$physics-exam-workflow` 从学科网选题、逐题改编，组一份高二物理单元卷。考机械振动、机械波和动量，先给出题型、分值与题源清单。

> 用 `$physics-exam-workflow` 审核这份学生卷和参考答案。先独立验算，再按题号给出问题、修改建议和受影响的评分点。

## 工作流

- [技能入口](SKILL.md)
- [组卷与命题](references/assembly.md)
- [独立审卷](references/review.md)
- [全卷验收与题源台账](references/acceptance.md)、[台账模板](assets/题源与改编.tsv)和[检查脚本](scripts/check_paper.py)
- [暖风排版规范](references/layout.md)
- [Word 生成与检查](references/word.md)及[导出脚本](scripts/export_word.py)
- [学生卷样张](assets/reference/exam.pdf)和[参考答案样张](assets/reference/answers.pdf)

细目表设计参考 [小智测评设计师](https://github.com/qizhitang/xiaozhi-skills/blob/main/teacher/general/xiaozhi-teach-exam-designer/SKILL.md)，试卷审核参考 [exam-pipeline](https://github.com/EtherealMingo/university-teacher-skills/blob/main/skills/exam-pipeline/SKILL.md)。
