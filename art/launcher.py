"""Εικονίδιο Android: ο λογαριασμός πάνω στο καρό τραπεζομάντιλο. Διαφανές φόντο δεν γίνεται: το Android βγάζει μαύρο, η Xiaomi λευκό."""
import os,subprocess
R=os.path.dirname(os.path.abspath(__file__))+'/../';RES=R+'app/src/main/res/';sh=lambda c:subprocess.run(c,shell=True,check=True)
sh(f"convert {R}web/ui/u_cloth.webp -resize 864x864^ -gravity center -extent 864x864 -alpha off /tmp/bg.png")
sh(f"convert {R}art/icon.png -trim +repage -resize 480x480 -background none -gravity center -extent 864x864 /tmp/b.png")
sh("convert /tmp/b.png \\( +clone -background '#0a1a33' -shadow 55x12+6+16 \\) +swap -background none -layers merge +repage /tmp/s.png")
sh("convert -size 864x864 xc:none \\( /tmp/b.png -background '#0a1a33' -shadow 55x12+0+0 \\) -gravity center -geometry +6+16 -composite /tmp/b.png -geometry +0+0 -composite /tmp/fg.png")
for n,k in dict(mdpi=1,hdpi=1.5,xhdpi=2,xxhdpi=3,xxxhdpi=4).items():
    d=f'{RES}mipmap-{n}/';s=int(108*k);i=int(48*k)
    sh(f"convert /tmp/bg.png -resize {s}x{s} -strip PNG24:{d}icon_bg.png");sh(f"convert /tmp/fg.png -resize {s}x{s} -strip PNG32:{d}icon_fg.png")
    sh(f"convert {d}icon_bg.png {d}icon_fg.png -composite -gravity center -crop {int(72*k)}x{int(72*k)}+0+0 +repage -resize {i}x{i} -strip PNG24:{d}icon.png")
