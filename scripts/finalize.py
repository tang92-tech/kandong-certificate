"""Finalize approved ImageGen design, preserving typography and inserting original logos."""
import argparse
from pathlib import Path
from PIL import Image,ImageOps
ROOT=Path(__file__).resolve().parents[1]
def box(s):
    v=tuple(int(x) for x in s.split(','))
    if len(v)!=4 or min(v)<0 or v[2]<=v[0] or v[3]<=v[1]: raise argparse.ArgumentTypeError('需要 x0,y0,x1,y1')
    return v

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--image',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--hd',action='store_true',help='同一设计导出 2160×2700，logo 坐标仍按 1080×1350 填写')
    p.add_argument('--logo-left',type=box,required=True,help='目标图像中的空白区坐标')
    p.add_argument('--logo-right',type=box,required=True)
    a=p.parse_args()
    factor=2 if a.hd else 1
    size=(1080*factor,1350*factor)
    if a.output.exists(): p.error('输出已存在，请保留原文件并换路径')
    im=Image.open(a.image).convert('RGBA')
    # Preserve every source pixel rather than crop certificate text.
    if abs(im.width/im.height-size[0]/size[1])>.02:p.error('源图比例不符，请使用 4:5 竖版设计')
    base=ImageOps.pad(im,size,method=Image.Resampling.LANCZOS,color='#faf7f0')
    for filename,b in [('evenbetter.png',a.logo_left),('futurists.png',a.logo_right)]:
        if b[2]>1080 or b[3]>1350:p.error('logo 空位越界')
        b=tuple(v*factor for v in b)
        logo=Image.open(ROOT/'assets'/filename).convert('RGBA')
        bounds=logo.getchannel('A').getbbox()
        if bounds:logo=logo.crop(bounds)
        logo=ImageOps.contain(logo,(b[2]-b[0],b[3]-b[1]),method=Image.Resampling.LANCZOS)
        base.alpha_composite(logo,(b[0],b[1]))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    base.convert('RGB').save(a.output,dpi=(300,300) if a.hd else (144,144))
    print(a.output)
if __name__=='__main__':main()
