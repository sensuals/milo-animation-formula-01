# Milo Animation Formula entry
# Writes the locked formula text to /output/entry.txt.
# Formula: paste-verbatim character, sound and look locks, a reusable
# prompt template, a concrete tool chain with settings, and scene deltas
# for Milo the Orange Cat and the Rain Lantern from rainy street to glow.

ENTRY = (
    'Milo and the Rain Lantern\n'
    '猫="Milo圆脸橘虎斑,奶油口鼻四爪,额头3纹尾3环,琥珀眼,左耳缺口,青项圈黄铜铃,头身1:2.5短腿"'
    '灯="圆纸雨灯,黑竹柄,灯面左下月牙纹"'
    '光="靛蓝#243B53,橘#F28C28,金#FFC857,35mm,WB/曝光锁,色温6500>3200,暖只灯周"\n'
    'milo_yuedeng+[猫][灯][光]+"时码,动作,机位,光线,亮度%,尾姿";负:变脸\n'
    '双锚:身份=母版永不被尾帧替换;动作锚=尾帧只带位置/亮度对齐下镜审定首帧。'
    'LoRA/IP只Milo层,SAM2蒙版重绘denoise.78蒙版外不动,友层独立,seed复现。\n'
    '1RealVisXL+sdxl_vae猫4视灯3态友2视,LoRA16/1200步(25图)milo_yuedeng;'
    '母版审定,吸管±6才动画,存workflow/版本/音模SHA256+分轨,明日复跑同片。'
    '2ComfyUI:LoRA.8+IPAdapterPlus.85按机位,AnimateDiff mm_sdxl_v10_beta ctx16 ov4,'
    'DDIM25步CFG7,SparseCtrl-RGB首尾.8,motion.5,seed421337;'
    '576x1024 60@12fps RIFE2x120@24fps,去闪Lanczos1080x1920。3重载只改delta。\n'
    '声:雨48kHz切点6帧crossfade不重启,无对白;步+铃880Hz贴触地帧;'
    'meow只录一次S2复用duck4dB;hum120+240Hz S1默S2触灯12帧淡入保持;钢琴68BPM E4G4A4G4:bars1-2>chime>全;'
    'rain-20 hum-26>-22,-14LUFS/-1dBTP,S4伞下lowpass2k,≤40ms。\n'
    'S1 0-5s远:左→右停灯左亮度0;尾抬头\n'
    'S2 5-10s推不越轴:爪触灯面meow亮度30;尾爪染金\n'
    'S3 10-15s中:慢眨雨丝成星点,檐下灰兔短耳红围巾撑伞等亮度70;尾看灯\n'
    'S4 15-20s近推:同伞分金光漫湿石亮度100;尾闭眼靠友\n'
    '质检对母版首中尾,偏差>5%/Milo裁剪SSIM<.92/ΔE>3/flicker>2%退回;'
    '查雨相位/拍点/hum。阶梯:蒙修中键>分跑2x30>motion.5>.3>重画首帧,永不升seed。'
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
