import os

ENTRY = """LOCK-7: 1 character,1 voice,0 drift
1 SHEET first:front/side/back/3-4+6 expressions,grey bg,same outfit. Nia,9:round face,amber eyes,3 freckles left cheek,black bob+teal clip,warm-brown skin,4.5 heads,mustard hoodie,indigo shorts,red sneakers;#E8A317/#26348A/#D93A2B. Paste anchor verbatim every prompt,never paraphrase.
2 SHOT=[anchor]+action/pose+35mm eye-level thirds+soft window-left 5600K+flat2D grain.15. NEG:extra fingers,age/face/hair/outfit change,text,logo,photoreal.
3 LOCK same seed/model/version;ref/LoRA/adapter .7-.85,style-ref .4;wardrobe,prop-side,bg plate fixed;end frame=next start,match eyeline/screen direction;4-6s/shot.
4 VOICE clone 60s clean;+2st,145wpm,breath-18dB.Record VO first,mouth to phonemes;close-up only if sync error<80ms.Ambience-28dB,music-20dB duck6dB,SFX on action frame.
5 denoise>deflicker>24>48fps pans only>upscale2x;1080x1920 H.264 16Mbps Rec709 -14LUFS. QC 1fps.
FIX drift:raise ref,regen sheet;flicker:less motion;bad lips:shorten/re-time line."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
