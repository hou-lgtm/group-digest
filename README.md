# Group Digest · 群日报预处理

把自行导出的 UTF-8 JSONL 按输入顺序整理成逐行文本，便于核对引用。只处理本地文件，未包含账号接入或聊天采集。Python 3.10+，仅标准库。

    python wg_digest.py --jsonl sample.jsonl --out digest.txt

示例结果为 10:12 [text] 示例成员: 周五演示，周四前完成测试。

输入每行一个对象，格式见 sample.jsonl。输出保留发言人和原文，请只处理有权使用的数据，分享前另行脱敏。此步骤不生成 AI 摘要。
