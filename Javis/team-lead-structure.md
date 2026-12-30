---
type: reference
status: active
created: 2026-12-28
updated: 2026-12-28
tags: [javis, team, cau-truc, trưởng-phó, approval]
---

# Cấu trúc trưởng nhóm - phó nhóm

Mục tiêu: Rút gọn approval chain từ O(n) agents xuống O(1) report trên team, tiết kiệm token của Sếp.

**Quyết định:** 2026-12-28, Sếp - em

## Nguyên tắc

1. **Mỗi team có 1 Trưởng (Team Lead) + 1 Phó (Vice Lead)**
2. **Trưởng = đại diện duy nhất báo cáo cho Sếp** trên mỗi vấn đề
3. **Phó = quản agent, tóm tắt, kiểm chứng** trước khi lên Trưởng
4. **Agent làm việc → báo cho Phó → Phó báo Trưởng → Trưởng báo Sếp**

## Cơ cấu 6 team

| Team | Người | Trưởng | Phó |
|---|---|---|---|
| **Digital** | 18 | Chiến lược gia chiến dịch PPC | Kiểm toán quảng cáo trả phí |
| **Creative** | 16 | Người sáng tạo nội dung | Biên tập viên |
| **Revenue** | 27 | Chiến lược gia quản lý khách hàng | Chiến lược gia deal |
| **Product** | 22 | Quản lý sản phẩm | Kiến trúc sư UX |
| **Insight** | 19 | Người tổng hợp nghiên cứu | Trợ lý gom dữ liệu |
| **Ops** | 27 | Quản lý vận hành | Chuyên gia tối ưu quy trình |

## Quy trình giao việc

### Trước (cũ - gây token burn)

```
Sếp giao việc
└─ Team Digital 18 người
   ├─ Agent A: "Chế độ Google Ads..."
   ├─ Agent B: "Chi phí tăng 5%..."
   ├─ Agent C: "Tracking issue..."
   └─ ... 15 agent khác
      → Sếp duyệt từng person 1 lần = 15-18 approval rounds
      → Token lãng phí chờ
```

### Sau (mới - Trưởng/Phó đại diện)

```
Sếp giao việc: "Soát tài khoản Google Ads"
└─ Team Lead Digital nhận
   ├─ gọi Vice Lead (Kiểm toán)
   │  └─ Vice Lead gom từ 18 agent:
   │     • Google: cost/click tăng, bid strategy sai
   │     • CTR: 2.3% → 1.8% (down 20%)
   │     • Tracking: event incomplete (fix cần 4h)
   │     • Recommend: reset bidding, audit conversion model
   │
   ├─ Team Lead tóm tắt dành cho Sếp:
   │  "Google Ads soát xong. 3 vấn đề:
   │   1) Bid strategy lỏng (impact: +$2K/tháng) - fix ngay
   │   2) Conversion tracking incomplete (high risk) - fix tuần sau
   │   3) Account structure có thể optimize thêm 15% (nice-to-have)
   │   Vice Lead (Kiểm toán) đứng ready nếu Sếp muốn deep dive."
   │
   └─ Sếp duyệt 1 lần duy nhất
      → Giảm từ 15-18 round xuống 1 round
      → Token tiết kiệm: approve nhanh, agent tiếp tục ngay
```

## Vai trò chi tiết

### Trưởng nhóm (Team Lead)

**Trách nhiệm:**
- Đại diện team trước Sếp trên mỗi task
- Lựa chọn Vice Lead làm việc nào
- Tóm tắt khuyến nghị từ Phó thành 3-5 bullet cho Sếp
- Nêu rõ: vấn đề, tác động, khuyến nghị, deadline, risk
- Chỉ nêu 1-2 quyết định chính cho Sếp, detail còn lại nằm ở phụ lục

**Không:**
- Không xin phép từng agent
- Không gọi Sếp cho mỗi issue nhỏ

### Phó nhóm (Vice Lead)

**Trách nhiệm:**
- Nhận công việc từ Team Lead
- Phân chia cho agent trong team
- Gom báo cáo từ từng agent thành 1 bảng/document
- Kiểm chứng: proof, số liệu, khuyến nghị (đừng để claim vô căn cứ)
- Tóm tắt dành cho Team Lead: "cái nào cần approval, cái nào đã xong"
- **Giáng mũi:** nếu agent báo sai, phải sửa trước khi lên Trưởng

**Không:**
- Không báo trực tiếp cho Sếp (trừ khi Team Lead chỉ định)
- Không phê duyệt việc ngoài mandate của team

### Agent (các thành viên còn lại)

**Trách nhiệm:**
- Làm việc theo assign từ Team Lead / Vice Lead
- Báo cáo tiến độ cho Vice Lead (không báo Sếp)
- Nêu issue/blocker cho Vice Lead để phân tích
- Làm theo khuyến nghị của Trưởng/Phó (escalation rule)

**Không:**
- Không gọi Sếp trực tiếp để xin approval
- Không bypass Phó/Trưởng để khiếu nại

## Escalation path

```
Agent → Vice Lead → Team Lead → Sếp

Mỗi tầng:
1) Giải quyết được → dừng
2) Cần approval → lên tầng trên
3) Cần Sếp quyết → Team Lead ghi rõ:
   - Vấn đề là gì
   - 2-3 phương án
   - Khuyến nghị của team (Pro/con)
   - Timeline
```

## Prompt template cho Trưởng khi báo cáo cho Sếp

```
Team [NAME] báo cáo [TASK NAME]:

**Tóm tắt:**
- [1-2 sentence kết quả chính]

**Chi tiết:**
1) [Issue/Output chính] - Tác động: [ảnh hưởng]
   → Khuyến nghị: [hành động]
   
2) [Issue/Output thứ 2] - Tác động: [ảnh hưởng]
   → Khuyến nghị: [hành động]

**Timeline:** [khi nào xong]
**Blockers:** [gì đang chặn, nếu có]
**Approve cần:** [cái gì cần Sếp chốt]

Vice Lead [TÊN] ở đây nếu cần deep dive.
```

## Cách triển khai

**Tuần 1 (28/12 - 03/01):**
- Gắn role "team_lead", "vice_lead" trong Javis Team tool (mỗi team)
- Sếp dùng lệnh `javis_team op=assign` để gắn role nếu cần
- Brief Trưởng + Phó (gửi file này cho họ)

**Tuần 2 (04/01 onwards):**
- Thử giao 1 task nhỏ cho Team Digital
- Xem flow: Phó làm → Trưởng tóm tắt → Sếp duyệt
- Điều chỉnh nếu cần

**Full scale:** Áp dụng cho tất cả team sau khi thử thành công

## Lợi ích

| Trước | Sau |
|---|---|
| Sếp approval 10-20 agent/task | Sếp approval 1 Trưởng/task |
| Token lãng phí chờ approval | Approval nhanh → agent tiếp tục |
| Agent báo lộn xộn | Vice Lead kiểm chứng trước |
| Sếp bị overload quyết định | Sếp quyết 1-2 điểm chính |

