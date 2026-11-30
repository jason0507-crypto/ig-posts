import subprocess, os
from PIL import Image, ImageChops
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
os.makedirs("crop",exist_ok=True)
for f in os.listdir("img"):
    im=Image.open(f"img/{f}").convert("RGB")
    diff=ImageChops.difference(im,Image.new("RGB",im.size,(255,255,255))).convert("L").point(lambda v:255 if v>28 else 0)
    l,t,r,b=diff.getbbox(); p=30
    im.crop((max(0,l-p),max(0,t-p),min(im.width,r+p),min(im.height,b+p))).save(f"crop/{f}")
I=f"file://{D}/crop/"
CSS="""*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#fff;font-family:'PingFang TC','Noto Sans TC',sans-serif;color:#1c1c1c;position:relative;overflow:hidden}
img{mix-blend-mode:multiply;filter:brightness(1.04) contrast(1.03)}
.ft{position:absolute;bottom:56px;left:120px;right:120px;display:flex;justify-content:space-between;font-size:30px;color:#999;letter-spacing:1px}
.acc{color:#8B5A2B}.tag{display:inline-block;background:#8B5A2B;color:#fff;font-size:36px;font-weight:700;padding:10px 26px;border-radius:40px}
h1{font-weight:900;line-height:1.15}p{line-height:1.5}"""
N=9
def ft(i): return f'<div class="ft"><span>@vensers__store</span><span>{i}/{N}</span></div>'
def prod(i,img,name,head,price,lines):
    li="".join(f"<div>{l}</div>" for l in lines)
    return f'''<div style="position:absolute;top:110px;left:120px;right:120px;height:660px;display:flex;align-items:center;justify-content:center"><img src="{I}{img}.png" style="max-width:780px;max-height:620px"></div>
    <div style="position:absolute;top:830px;left:120px;right:120px">
    <div style="font-size:34px;color:#888">{name}</div>
    <h1 style="font-size:76px;margin:10px 0 22px">{head}</h1>
    <div style="margin-bottom:22px"><span class="tag">{price}</span></div>
    <div style="font-size:36px;line-height:1.6;color:#444">{li}</div></div>{ft(i)}'''
S=[]
S.append(f'''<div style="position:absolute;top:130px;left:120px;right:120px">
<h1 style="font-size:100px">交換禮物<br><span class="acc">1,500 元內</span></h1>
<p style="font-size:46px;margin-top:28px;color:#555">送真皮皮夾，最不會出錯</p></div>
<div style="position:absolute;top:760px;left:60px;right:60px;display:flex;justify-content:center;align-items:center;gap:20px">
<img src="{I}NB600401.png" style="width:290px"><img src="{I}NB368201.png" style="width:340px"><img src="{I}NB0154801.png" style="width:290px"></div>{ft(1)}''')
row="".join(f'<img src="{I}{x}.png" style="width:170px">' for x in ["NB802702","NB5302815","NB368201","NB0154801","NB600401"])
S.append(f'''<div style="position:absolute;top:200px;left:120px;right:120px">
<h1 style="font-size:84px">預算不高，<br>又怕對方<br>收進抽屜？</h1>
<p style="font-size:46px;margin-top:50px;color:#444">皮夾每天都會用到。<br>這 <span class="acc" style="font-weight:700">5 個牛皮皮夾</span>都在 NT$1,500 內。</p></div>
<div style="position:absolute;top:1000px;left:40px;right:40px;display:flex;justify-content:center;gap:14px">{row}</div>{ft(2)}''')
S.append(prod(3,"NB802702","牛皮名片夾 NB802702 瘋馬皮","1,000 元內首選","NT$780",["11×7×2cm","卡片 5 層＋零錢袋"]))
S.append(prod(4,"NB5302815","牛皮短夾 NB5302815 黑色","小又薄","NT$1,280",["11.5×9.2×1.5cm","卡片 3 層、鈔票 2 層"]))
S.append(prod(5,"NB368201","牛皮短夾 NB368201 黑色","卡片多的人選這個","NT$1,280",["卡片 10 層、照片 2 層","拉鍊袋＋零錢袋"]))
S.append(prod(6,"NB0154801","牛皮短夾 NB0154801 咖啡","不想送黑色的話","NT$1,280",["卡片 8 層、鈔票 2 層","拉鍊袋＋零錢袋"]))
S.append(prod(7,"NB600401","牛皮短夾 NB600401 瘋馬皮","預算剛好 1,500","NT$1,480",["卡片 8 層＋拉鍊袋","厚度 1.5cm"]))
rows=[("NB802702 名片夾","1,000 內","780"),("NB5302815 黑","小又薄","1,280"),("NB368201 黑","卡片最多","1,280"),("NB0154801 咖啡","不撞黑","1,280"),("NB600401 瘋馬皮","剛好 1,500","1,480")]
tr="".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:30px 0;border-bottom:2px solid #eee;font-size:42px"><span><b>{a}</b><span style="color:#888;margin-left:20px;font-size:36px">{b}</span></span><span class="acc" style="font-weight:700">NT${c}</span></div>' for a,b,c in rows)
S.append(f'''<div style="position:absolute;top:150px;left:120px;right:120px"><h1 style="font-size:84px;margin-bottom:40px">5 款一次看</h1>{tr}
<p style="font-size:36px;color:#666;margin-top:46px">全部牛皮外層<br>官網搜尋「牛皮潮流皮夾」</p></div>{ft(8)}''')
S.append(f'''<div style="position:absolute;top:640px;left:0;right:0;display:flex;justify-content:center"><img src="{I}NB600401b.png" style="height:520px"></div>
<div style="position:absolute;top:170px;left:120px;right:120px;text-align:center">
<h1 style="font-size:84px">先存起來，<br>抽完籤再挑</h1>
<p class="acc" style="font-size:52px;font-weight:900;margin-top:36px">vensers.com.tw</p>
<p style="font-size:34px;margin-top:16px;color:#666">門市：京站｜新光三越站前｜誠品敦化｜誠品板橋<br>新光台南小西門｜高雄大遠百</p></div>{ft(9)}''')
os.makedirs("html",exist_ok=True)
for i,s in enumerate(S,1):
    open(f"html/s{i}.html","w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{s}</body></html>")
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--hide-scrollbars","--window-size=1080,1350",f"--screenshot={D}/html/{i:02d}.png",f"file://{D}/html/s{i}.html"],capture_output=True)
    Image.open(f"html/{i:02d}.png").convert("RGB").save(f"{i:02d}.jpg",quality=92)
ims=[Image.open(f'{i:02d}.jpg').resize((360,450)) for i in range(1,10)]
c=Image.new('RGB',(1800,900),'#ddd')
for i,m in enumerate(ims): c.paste(m,((i%5)*360,(i//5)*450))
c.save('preview.png')
