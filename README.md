# 看懂增长定制结业证书 · 第三版

只做 4:5 竖版，以朋友圈和社媒线上分享为主。暖白、九两微缩实物讲解风；先访谈、确认脱敏文字，再由当前账号的 ImageGen 设计整张证书。揭幕、出海、盖章三条模板线，随行业换产品与场景。姓名下称号统一为“结业学员”，顶部 logo 直接使用原件，不套白框或描边。

## 安装和使用
把整个 kandong-certificate 文件夹复制到 Mac 的 ~/.codex/skills/ 或 Windows 的 %USERPROFILE%\.codex\skills\，重启会话，调用：

使用 $kandong-certificate 给我生成结业证书。

出图前，技能会先把完整作图描述词存成课程目录下的 `证书/作图描述词.txt`；如果 Codex 出不了图，把全文复制到 ChatGPT 网页或手机 App 里，按说明附上参考图出图，生成后照常逐字核对全部文字。

原始访谈保留本地；生图需要发送学员确认的脱敏文案及无品牌参考，不能承诺全程离线。不出现平台、企业和业务指标，只写学员真实完成的事。产品照片先在本地遮去敏感标识再确认使用，不能直接发送敏感原图。

## 导出
Python 3.10+，Pillow（requirements.txt）。下面的 logo 坐标以 1080×1350 画布为基准；必须实际读图选干净留白，不覆盖文字。源图必须为 4:5 或非常接近的竖版。

Mac：
```sh
python3 -m pip install -r requirements.txt
python3 scripts/finalize.py --image "已核对设计原图.png" --output "我的课程/证书/证书_竖版.png" --logo-left 60,35,240,90 --logo-right 850,35,1020,90
```

Windows PowerShell：
```powershell
py -3 -m pip install -r requirements.txt
py -3 scripts/finalize.py --image "已核对设计原图.png" --output "$env:USERPROFILE\Documents\我的课程\证书\证书_竖版.png" --logo-left 60,35,240,90 --logo-right 850,35,1020,90
```

默认交付：课程目录/证书/证书_竖版.png（1080×1350）和毕业寄语.md。脚本只保全画面缩放及插入原件 logo，文字由 ImageGen 完整设计。

## 想自己打印
说“给我一张高清版”，技能按同一张确认过的设计输出 2160×2700，文件名证书_高清版.png。打印建议用卡纸或相纸。对应命令加 `--hd`，输出另选新文件；logo 坐标仍填普通版坐标，脚本会自动翻倍。优先使用最高分辨率原图；增加导出像素不会凭空增加细节，不承诺未经打样的印刷效果。

```sh
python3 scripts/finalize.py --image "已核对设计原图.png" --output "我的课程/证书/证书_高清版.png" --hd --logo-left 60,35,240,90 --logo-right 850,35,1020,90
```

逐字核对最多三次带字生成，仍错才进入姓名和成果留白补字，固定字有错仍不得交付。每张保存生成方法及核对记录，最后检查手机预览。真实学员文件不放回公开仓库。

## 素材
角色与风格参考来自公开 jiuliang-scenes，logo 为官方原件；品牌素材不代表放弃商标权，也不代表可冒充官方资质认证。字体附 OFL，示例均为虚构学员。编号只作纪念，不能验证。

统一口号：把重复交给 AI，把时间还给热爱。
