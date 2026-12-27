# 物理组卷与排版

这是一个 Codex 技能，用于高中物理周练、单元卷、期中期末卷和模考的命题、组卷、审卷与暖风版式排版。完整组卷默认交付学生卷、参考答案与评分标准的可编辑 Word 和印刷 PDF，并附 LaTeX/TikZ 源码。配套答题卡同步生成 Word 和 PDF。

- **组卷**。按给定范围和题源编制细目表，安排题型、分值和难度梯度，保留题目出处。
- **审卷**。先独立解题，再核对参考答案和评分点。重点检查波形与波前、多解分支、碰撞过程、电表分流及读数精度。
- **修订**。改题后同步对应的配图、答案和评分点。已有 LaTeX/TikZ 项目可以沿用原排版出卷。

## 安装到 Codex

把仓库克隆到 Codex 的用户技能目录。

```sh
git clone https://github.com/xingxidong/physics-exam-workflow.git "$HOME/.codex/skills/physics-exam-workflow"
```

如配置过 `CODEX_HOME`，将目标目录改为该目录下的 `skills/physics-exam-workflow`。也可以下载 ZIP，解压后将含有 `SKILL.md` 的目录命名为 `physics-exam-workflow`，放到同一个位置。

## 使用示例

> 用 `$physics-exam-workflow` 按我提供的题库组一份高二物理单元卷。考机械振动、机械波和动量，先给出题型、分值与题源清单。

> 用 `$physics-exam-workflow` 审核这份学生卷和参考答案。先独立验算，再按题号给出问题、修改建议和受影响的评分点。

## 工作流

- [技能入口](SKILL.md)
- [组卷与命题](references/assembly.md)
- [独立审卷](references/review.md)
- [暖风排版规范](references/layout.md)
- [Word 生成与检查](references/word.md)及[导出脚本](scripts/export_word.py)
- [学生卷样张](assets/reference/exam.pdf)和[参考答案样张](assets/reference/answers.pdf)

细目表设计参考 [小智测评设计师](https://github.com/qizhitang/xiaozhi-skills/blob/main/teacher/general/xiaozhi-teach-exam-designer/SKILL.md)，试卷审核参考 [exam-pipeline](https://github.com/EtherealMingo/university-teacher-skills/blob/main/skills/exam-pipeline/SKILL.md)。
