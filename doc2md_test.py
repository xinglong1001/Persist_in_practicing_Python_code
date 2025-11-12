from markitdown import MarkItDown

# 基本使用
md = MarkItDown(enable_plugins=True)  # 设置为 True 启用插件
result = md.convert("python学习和基础202510.docx")
#print(result.text_content)

with open("python3_study_note_Willson.md","w+") as fp:
    fp.write(result.text_content)
    fp.flush()

