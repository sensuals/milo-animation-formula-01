# Milo Animation Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: paste-verbatim character, sound and look locks, a reusable
# prompt template, a concrete tool chain with settings, and scene deltas
# for Milo the Orange Cat and the Rain Lantern from rainy street to glow.

ENTRY = (
    'Milo the Orange Cat and the Rain Lantern CHAR(paste verbatim):"Milo small round orange tab'
    'by,cream muzzle,3 brow stripes,amber eyes,nicked L-ear,teal collar+brass bell,short legs" '
    'SOUND(paste):"rain on tin,lantern hum120Hz,piano72BPM C-maj,no dialogue,1 meow file reused'
    ' S2" LOOK(paste):"#2E5EAA/#FF8C42/#FFD166,rainlight,shallow DOF,push-in" TPL:[CHAR][SOUND]'
    '[LOOK]+"S#:action,framing,light;end pose" CHAIN:1 MJv6.1 --ar16:9 --cref MiloSheet --cw100'
    ' --seed421337 --style raw:4-view sheet+still/scene 2 Kling3.0 i2v5s Element=MiloSheet crea'
    't.35 push4% Start=still End=next 3 ElevenLabs rain-18dB hum-24dB piano-14LUFS S1 wide rain'
    'y street:trots puddles,ears down,far glow;end looks up S2 close alley:finds lantern,paw on'
    ' glass,meow,hum on;end paw lit S3 med bridge:carries lantern,rain eases,gold grows;end mid'
    '-bridge S4 close porch:sets lantern down,curls beside,glow fills;end eyes shut QC:reject d'
    'rift stripes/collar/bell/shape/palette/hum;rerun1 var. Carry locks/seed/sheet fixed.'
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
