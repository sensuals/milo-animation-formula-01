# Milo Animation Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: paste-verbatim character, sound and look locks, a reusable
# prompt template, a concrete tool chain with settings, and scene deltas
# for Milo the Orange Cat and the Rain Lantern from rainy street to glow.

ENTRY = (
    'Milo the Orange Cat and the Rain Lantern\n'
    '猫="Milo圆脸橘虎斑,奶油口鼻四爪,额头3纹尾3环,琥珀眼,左耳缺口,青项圈黄铜铃,头身1:2.5短腿"'
    '灯="圆纸雨灯,黑竹柄,灯面左下月牙纹"'
    '光="靛蓝#243B53,橘#F28C28,金#FFC857,35mm,相机WB/曝光固定,色温6500>3200,暖光只染灯周"\n'
    'milo_yuedeng+[猫][灯][光]+"时码,动作,机位,光线,亮度%,尾姿";负面:变脸\n'
    '双锚:身份锚=只读母版图不被尾帧替换;动作锚=尾帧只带位置/亮度,尾帧对齐下镜审定首帧。'
    'IPAdapter+LoRA只作用Milo层,SAM2蒙版重绘变化区denoise.78,seed复现。\n'
    '流程:1 RealVisXL+sdxl_vae猫4视角灯3态,LoRA16/1200步(25图)milo_yuedeng;'
    '母版首尾帧审定,存workflow/版本/音模SHA256。'
    '2 ComfyUI:LoRA.8+IPAdapterPlus-ViT-H.85(按机位取母版),AnimateDiff mm_sdxl_v10_beta ctx16 ov4,'
    'DDIM25步CFG7,SparseCtrl-RGB首尾.8,motion.5,seed421337;'
    '576x1024生成60帧@12fps RIFE2x至120帧@24fps,去闪调色后Lanczos至1080x1920。3 重载只改delta。\n'
    '声音一条线:雨底48kHz切点6帧crossfade不重启,无对白;脚步+铃按触地帧贴;'
    'meow.wav只录一次S2复用ducking4dB;hum120Hz随亮度淡入;钢琴68BPM E4G4A4G4:bars1-2>chime>全;'
    'rain-20 hum-26>-22,-14LUFS,S4 lowpass2kHz。\n'
    'S1 0-5s远:左→右停灯左亮度0;尾抬头\n'
    'S2 5-10s不越轴:爪触灯面meow亮度30;尾爪染金\n'
    'S3 10-15s中:慢眨雨丝成星点亮度70;尾看灯\n'
    'S4 15-20s近:廊檐下蜷卧暖光漫湿石亮度100;尾闭眼\n'
    '质检对母版首/中/尾,偏差>5%/Milo裁剪SSIM<.92/ΔE>3/flicker>2%退回;'
    '查切点雨相位/拍点/hum连续。阶梯:motion.5>.3>重画首帧>seed+1≤3次。'
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
