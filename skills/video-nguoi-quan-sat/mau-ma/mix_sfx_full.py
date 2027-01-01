# Mix full 3-part voiceover (P1 + P2 + P3) + timed studio SFX -> audio_full_sfx.m4a
# Also mix Part 3 standalone voiceover + timed studio SFX -> audio_p3_sfx.m4a
import subprocess, os

PROJ = r'd:\ANTIGRAVITY\NQS\sala-thu-thiem'
ASSETS = os.path.join(PROJ, 'canh', 'assets')
SFX_M = r'C:\Users\Admin\.agents\skills\media-use\audio\assets\sfx'
SFX_D = r'C:\Users\Admin\.agents\skills\dat-nen-tinh\mau-ma\assets\sfx'

SFX = {
    'whoosh_big': os.path.join(SFX_M, 'whoosh-cinematic.mp3'),
    'whoosh':     os.path.join(SFX_M, 'whoosh-short.mp3'),
    'pop':        os.path.join(SFX_M, 'pop.mp3'),
    'typing':     os.path.join(SFX_M, 'typing.mp3'),
    'impact':     os.path.join(SFX_M, 'impact-bass-1.mp3'),
    'ping':       os.path.join(SFX_M, 'ping.mp3'),
    'road':       os.path.join(SFX_D, 'tuyen-duong-cong-nghe.wav'),
}

def mix_with_sfx(voice_in, cues, out_mp3):
    """Mix voice_in (at 1.0 vol) with list of (time_sec, sfx_key, volume) into out_mp3."""
    cmd = ['ffmpeg', '-y', '-i', voice_in]
    for _, key, _ in cues:
        cmd.extend(['-i', SFX[key]])
    filters = ['[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.05[v0]']
    labels = ['[v0]']
    for idx, (t_sec, _, vol) in enumerate(cues, start=1):
        ms = int(round(t_sec * 1000))
        lbl = f'[s{idx}]'
        filters.append(f'[{idx}:a]aresample=44100,aformat=channel_layouts=stereo,volume={vol:.2f},adelay={ms}|{ms}{lbl}')
        labels.append(lbl)
    filters.append(f'{"".join(labels)}amix=inputs={len(labels)}:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[out]')
    cmd.extend(['-filter_complex', ';'.join(filters), '-map', '[out]', '-c:a', 'aac', '-b:a', '192k', out_mp3])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"Mixed {len(cues)} SFX cues -> {out_mp3}")

# 1. Concat raw voiceovers P1 + P2 + P3
v_full_raw = os.path.join(ASSETS, 'audio_full_raw.m4a')
subprocess.run([
    'ffmpeg', '-y',
    '-i', os.path.join(ASSETS, 'audio.mp3'),
    '-i', os.path.join(ASSETS, 'audio_p2.mp3'),
    '-i', os.path.join(ASSETS, 'audio_p3.mp3'),
    '-filter_complex', '[0:a][1:a][2:a]concat=n=3:v=0:a=1[a]',
    '-map', '[a]', '-c:a', 'aac', '-b:a', '192k', v_full_raw
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Part 1 offsets (0.00 -> 33.62s)
P1_CUES = [
    (0.10,  'whoosh_big', 0.38), # Máy bay bay vào kéo chữ
    (1.75,  'pop',        0.42), # Chữ tách ra & rớt ngang
    (8.10,  'pop',        0.34), # Polaroid Marina Bay
    (10.00, 'pop',        0.34), # Polaroid Phố Đông
    (11.80, 'pop',        0.34), # Polaroid Gangnam
    (14.10, 'impact',     0.38), # TP. HỒ CHÍ MINH DOF blur
    (19.40, 'whoosh_big', 0.36), # Chuyển sang Cảnh 2 Bản đồ Sala
    (22.80, 'typing',     0.22), # 3 thanh thông số đỏ
    (25.00, 'ping',       0.26), # 5 phân khu Color-blend
    (29.00, 'impact',     0.36), # Câu chốt "Có gì bên trong KĐT Sala?"
]

# Part 2 offsets (local 0.00 -> 48.24s; global +33.62s)
P2_OFF = 33.624
P2_CUES = [
    (P2_OFF + 0.10,  'whoosh',     0.32), # Vào Phần 2 tổng quan Sala
    (P2_OFF + 1.80,  'typing',     0.22), # 3 thanh đỏ Đại Quang Minh / 2013 / 128,6 ha
    (P2_OFF + 10.20, 'whoosh_big', 0.34), # Zoom rộng Phường An Khánh
    (P2_OFF + 15.20, 'whoosh',     0.30), # Zoom xoay -22° vào Sala
    (P2_OFF + 24.60, 'ping',       0.32), # Saroma Villa 177 biệt thự
    (P2_OFF + 33.30, 'pop',        0.30), # Sari Town
    (P2_OFF + 34.40, 'pop',        0.30), # Shophouse Nguyễn Cơ Thạch
    (P2_OFF + 37.40, 'ping',       0.28), # Sarimi
    (P2_OFF + 38.30, 'ping',       0.28), # Sarina
    (P2_OFF + 39.10, 'ping',       0.28), # Sadora
    (P2_OFF + 42.60, 'impact',     0.38), # Chốt "Cộng đồng cư dân tinh hoa"
]

# Part 3 cues (local 0.00 -> 105.02s; global +81.86s)
P3_LOCAL = [
    (0.15,  'impact',     0.36), # Hook "Lý do nào khiến KĐT Sala..."
    (4.60,  'whoosh',     0.32), # Mở bản đồ giao thông
    (11.00, 'road',       0.28), # Vẽ Đại lộ Mai Chí Thọ + Map dim -1.5 EV
    (12.60, 'whoosh',     0.26), # Vẽ Nguyễn Cơ Thạch
    (17.60, 'road',       0.26), # Vẽ Cầu Ba Son -> Quận 1
    (24.40, 'road',       0.28), # Vẽ Cao tốc TP.HCM – Long Thành – Dầu Giây
    (29.50, 'whoosh_big', 0.34), # Chuyển sang Cảnh 5 Lâm viên 150 ha
    (44.70, 'pop',        0.32), # Thanh 24% Xây dựng / 76% Mảng xanh
    (47.70, 'whoosh',     0.28), # Thẻ Singapore trượt lên
    (54.80, 'whoosh_big', 0.32), # Chuyển sang Cảnh 6 Tiện ích
    (63.40, 'pop',        0.30), # Polaroid VAS
    (65.40, 'pop',        0.30), # Polaroid Thể thao
    (66.50, 'pop',        0.30), # Polaroid Bến du thuyền
    (67.90, 'pop',        0.30), # Polaroid Socar Mall
    (74.40, 'whoosh_big', 0.34), # Chuyển sang Cảnh 7 An ninh 24/7
    (89.60, 'pop',        0.28), # Lớp an ninh 01
    (92.60, 'pop',        0.28), # Lớp an ninh 02
    (96.00, 'pop',        0.28), # Lớp an ninh 03
    (99.90, 'impact',     0.42), # Banner chốt đỏ "Riêng tư & An toàn tuyệt đối"
]
P3_OFF = 33.624 + 48.240
P3_GLOBAL = [(t + P3_OFF, k, v) for t, k, v in P3_LOCAL]

mix_with_sfx(os.path.join(ASSETS, 'audio_p3.mp3'), P3_LOCAL, os.path.join(ASSETS, 'audio_p3_sfx.m4a'))
mix_with_sfx(v_full_raw, P1_CUES + P2_CUES + P3_GLOBAL, os.path.join(ASSETS, 'audio_full_sfx.m4a'))
