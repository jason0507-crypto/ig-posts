import subprocess, os
D=os.getcwd(); I=f"file://{D}/img/"
CSS="""*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#fff;font-family:'PingFang TC','Noto Sans TC',sans-serif;color:#1c1c1c;position:relative;overflow:hidden}
.ft{position:absolute;bottom:56px;left:120px;right:120px;display:flex;justify-content:space-between;font-size:30px;color:#999;letter-spacing:1px}
.acc{color:#B5703A}.tag{display:inline-block;background:#B5703A;color:#fff;font-size:36px;font-weight:700;padding:10px 26px;border-radius:40px}
img{mix-blend-mode:multiply;filter:brightness(1.04) contrast(1.03)}h1{font-weight:900;line-height:1.15}p{line-height:1.5}"""
N=9
def ft(i): return f'<div class="ft"><span>vensers.com.tw</span><span>{i}/{N}</span></div>'
def prod(i,img,name,head,price,lines,extra=""):
    li="".join(f"<div>{l}</div>" for l in lines)
    return f'''<img src="{I}{img}.png" style="position:absolute;top:70px;left:50%;transform:translateX(-50%);height:760px">
    <div style="position:absolute;top:850px;left:120px;right:120px">
    <div style="font-size:34px;color:#888">{name}</div>
    <h1 style="font-size:76px;margin:10px 0 22px">{head}</h1>
    <div style="display:flex;align-items:center;gap:24px;margin-bottom:22px"><span class="tag">{price}</span>{extra}</div>
    <div style="font-size:36px;line-height:1.6;color:#444">{li}</div></div>{ft(i)}'''
S=[]
S.append(f'''<img src="{I}RB066101.png" style="position:absolute;top:470px;left:50%;transform:translateX(-50%);height:800px">
<div style="position:absolute;top:130px;left:120px;right:120px">
<h1 style="font-size:104px"><span class="acc">NT$990</span><br>的通勤後背包</h1>
<p style="font-size:44px;margin-top:28px;color:#555">上班上課，背一個就夠</p></div>{ft(1)}''')
row="".join(f'<img src="{I}{x}.png" style="height:300px">' for x in ["RB066101","RE660103","RB223706","RB0980403","S1000101"])
S.append(f'''<div style="position:absolute;top:200px;left:120px;right:120px">
<h1 style="font-size:84px">口袋太少？<br>肩帶太短？<br>怕撞包？</h1>
<p style="font-size:46px;margin-top:50px;color:#444">後背包 15 款裡，<br>我們挑了最常被問的 <span class="acc" style="font-weight:700">5 款</span>。</p></div>
<div style="position:absolute;top:900px;left:40px;right:40px;display:flex;justify-content:center;gap:0">{row}</div>{ft(2)}''')
S.append(prod(3,"RB066101","都會風後背包 RB066101 深灰","最多人選的一個","NT$990",["30×39×11cm，A4 文件直放","外袋 5 個＋夾層，小東西分開放"]))
S.append(prod(4,"RE660103","都會風後背包 RE660103 黑色","口袋控會愛","NT$1,180",["外袋 7、內袋 3，附鑰匙扣","31×41×15cm，這次最能裝"],'<span style="font-size:36px;color:#c0392b;font-weight:700">僅剩 6 件</span>'))
S.append(prod(5,"RB223706","都會風後背包 RB223706 粉色","奶茶粉，不撞包","NT$990",["35×36×12cm 寬版","外袋 5、內袋 3，雙提把"]))
S.append(prod(6,"RB0980403","都會風後背包 RB0980403 黑色","小個子背剛好","NT$990",["26×34×13cm 輕巧尺寸","背帶 40-85cm，背起來不垮"]))
S.append(prod(7,"S1000101","多功能時尚後背包 S1000101 藍色","手提、側背、後背","NT$1,680",["背帶 85-142cm 長度可調","外袋 7 個，30×40×13cm"]))
rows=[("RB066101 深灰","最熱門","990"),("RE660103 黑色","最能裝","1,180"),("RB223706 粉色","不撞包","990"),("RB0980403 黑色","最輕巧","990"),("S1000101 藍色","一包三背","1,680")]
tr="".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:30px 0;border-bottom:2px solid #eee;font-size:42px"><span><b>{a}</b><span style="color:#888;margin-left:20px;font-size:36px">{b}</span></span><span class="acc" style="font-weight:700">NT${c}</span></div>' for a,b,c in rows)
S.append(f'''<div style="position:absolute;top:150px;left:120px;right:120px"><h1 style="font-size:84px;margin-bottom:40px">5 款一次看</h1>{tr}
<p style="font-size:36px;color:#666;margin-top:46px">尼龍外層・棉＋聚酯纖維內裡<br>後背包共 15 款，NT$990 起</p></div>{ft(8)}''')
S.append(f'''<img src="{I}RE660103b.png" style="position:absolute;top:620px;left:50%;transform:translateX(-50%);height:640px">
<div style="position:absolute;top:180px;left:120px;right:120px;text-align:center">
<h1 style="font-size:88px">挑好顏色了嗎？</h1>
<p style="font-size:44px;margin-top:36px;color:#444">官網搜尋「都會風後背包」</p>
<p class="acc" style="font-size:56px;font-weight:900;margin-top:18px">vensers.com.tw</p></div>{ft(9)}''')
os.makedirs("out",exist_ok=True)
for i,s in enumerate(S,1):
    open(f"s{i}.html","w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{s}</body></html>")
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--hide-scrollbars","--window-size=1080,1350",f"--screenshot={D}/out/{i:02d}.png",f"file://{D}/s{i}.html"],capture_output=True)
    subprocess.run(["sips","-s","format","jpeg","-s","formatOptions","92",f"out/{i:02d}.png","--out",f"out/{i:02d}.jpg"],capture_output=True)
print(sorted(os.listdir("out")))
