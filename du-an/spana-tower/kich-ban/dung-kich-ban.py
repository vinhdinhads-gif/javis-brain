import io, math, re, html

DRIVE='https://drive.google.com/drive/folders/18SL0fRD-9nWYeGzJ4veaCsmu0Hl2eMiM'
DIST='https://www.sun-spanatower.com/'
SHEET='https://docs.google.com/spreadsheets/d/1QGcY5nzH78ftfVJFR7NZREVt2W3i_6fq76P6Bv_OETk'
VNE='https://vnexpress.net/loi-the-tam-nhin-cua-can-penthouse-sun-group-nam-da-nang-5108296.html'
NUT='https://viettimes.vn/da-nang-khoi-cong-cum-nut-giao-thong-cau-hoa-xuan-gan-1400-ty-dong-post204959.html'
AEON='https://tienphong.vn/hien-trang-khu-dat-hon-10-ha-xay-dung-aeon-mall-da-nang-hoa-xuan-post1860821.tpo'
def a(u,t): return f'<a href="{u}">{t}</a>'
drive=a(DRIVE,'Drive dự án'); poster='Poster booking'

def table(head,rows):
    o='<table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'
    for r in rows: o+='<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>'
    return o+'</table>'
def mmss(s): return f'{s//60}:{s%60:02d}'

def build(fn,title,dau_bai,scenes,chu_nho,hooks,caption,tags,check,sources,review):
    t=0; rows=[]
    for voice,img,text,sfx,hook,src in scenes:
        n=len([w for w in re.split(r'[\s\-]+',voice) if re.search(r'\w',w)])
        d=max(5,math.ceil(n/3.7))
        rows.append([f'{mmss(t)}-{mmss(t+d)}',voice,img,text,sfx,hook,src]); t+=d
    assert 90<=t<=180,(fn,t)
    o=f'<!doctype html><meta charset="utf-8"><title>{title}</title><style>body{{font-family:Arial;max-width:1200px;margin:24px auto;padding:0 12px}}table{{border-collapse:collapse;width:100%;font-size:13px}}td,th{{border:1px solid #999;padding:6px;vertical-align:top}}</style><h1>{title}</h1>'
    o+='<h2>Đầu bài</h2>'+table(['Mục','Nội dung'],dau_bai+[['Độ dài',f'{mmss(t)}, tính 3,7 âm tiết/giây trên lời đọc phiên âm']])
    o+='<h2>Bảng dựng</h2>'+table(['Thời gian','Lời đọc','Hình ảnh','Chữ trên màn hình','SFX','Móc giữ chân và nhịp (1-5)','Nguồn'],rows)
    ul=lambda l:'<ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
    o+='<h2>Chữ nhỏ</h2>'+ul(chu_nho)
    o+='<h2>Lời đọc liền mạch (phiên âm)</h2>'+''.join(f'<p>{s[0]}</p>' for s in scenes)
    o+='<h2>Hook A/B</h2>'+ul(hooks)
    o+='<h3>Caption</h3>'+''.join(f'<p>{c}</p>' for c in caption)
    o+=f'<h3>Hashtag</h3><p>{tags}</p><p>Chưa tra lượng tìm kiếm.</p>'
    o+='<h2>Cần kiểm trước khi thu</h2>'+table(['Việc','Cần làm'],check)
    o+='<h2>Bảng nguồn</h2>'+table(['Số liệu','Nguồn','Ghi chú'],sources)
    o+='<h2>Rà soát A-F</h2>'+table(['Nhóm','Câu','Xử lý'],review)
    io.open(fn,'w',encoding='utf-8').write(o); print(fn,mmss(t),len(scenes))

LUU_Y='Giá theo poster booking, giá thanh toán sớm; chưa xác nhận VAT và phí bảo trì. Hình ảnh minh họa.'
GIA_SRC=[poster,poster,'Poster không ghi ngày hết hiệu lực, VAT, phí bảo trì']
CK=['Chiết khấu 5% khi thanh toán sớm 95%',a(SHEET,'Google Sheet dự án'),'Áp dụng tháng 1/2027, muộn nhất 25/1/2027. Sau ngày này phải thu lại đoạn giá và hook']
NUTS=['Cụm nút giao chân cầu Hòa Xuân đã khởi công',a(NUT,'VietTimes'),'Khởi công 25/8/2026. Tổng vốn các báo ghi lệch nhau nên không nêu']
AEONS=['Aeon Mall Hòa Xuân (dự kiến)',a(AEON,'Tiền Phong'),'Mốc khởi công dự kiến tháng 11/2026, chưa thấy tin đã khởi công']
TRAN=['Trần 7 m tim tường',a(VNE,'VnExpress')+', '+a(DIST,'trang phân phối'),'Lệch nguồn: báo và poster ghi 7 m; trang phân phối ghi thông thủy 6,5 m, có chỗ 6 m']
COMMON_CHECK=[['Hàng và giá','Căn còn bán không; giá đã gồm VAT, phí bảo trì chưa; hạn 25/1/2027 còn đúng không'],
 ['Chính sách','"70% nhận nhà" và "hỗ trợ lãi suất 24 tháng" lấy từ bài viết chung cho dòng penthouse; đã bỏ khỏi lời đọc, sàn xác nhận rồi mới thêm'],
 ['Tầm nhìn','Bay flycam ở cao độ tầng 22 để đối chiếu hướng sông'],
 ['Nắng gió','Hướng cửa, luồng gió là suy từ bản vẽ; đối chiếu trước khi dựng'],
 ['Pháp lý','Văn bản đủ điều kiện bán (chưa có thì không đăng thẻ #SpanaTower); có được làm tầng lửng không; trần theo hợp đồng']]

# ===== 1: S1.22.31 =====
s1=[
('S một, hai hai, ba mốt. Sáu mươi bảy mét vuông mà trần cao bảy mét, giá thanh toán sớm sáu phẩy một lăm tỷ.',
 'Mở thẳng trong căn, máy ngẩng từ sofa lên hết vách kính. 3D cần dựng thêm: đi trong căn','S1.22.31 · 67,4 M² · TRẦN 7 M<br>6,15 TỶ<br><small>giá thanh toán sớm, chưa xác nhận VAT</small>','Riser, bass drop ở số giá','Mã căn và hai con số ngay câu đầu · 5',f'{poster}, {a(VNE,"VnExpress")}'),
('Vì trần cao, bản vẽ gợi ý thêm một tầng lửng bốn mươi bảy mét, để chỗ ngủ và chỗ làm tách khỏi phòng khách.',
 'Căn tách khỏi tòa, hai tầng rời nhau. 3D đã dựng: cảnh B, 0-3 s','LỬNG 47 M² (gợi ý)','Whoosh xoay, click','Căn nhỏ mà được hai tầng · 4',drive),
('Mở cửa sổ phía Tây Bắc là quay về sông. Lô gia Tây Nam mở xuống khu Hòa Xuân.',
 'Hai nón nhìn mở lần lượt. 3D cần dựng thêm: nón nhìn','TÂY BẮC: SÔNG · TÂY NAM: LÔ GIA','Click mỗi nón','Thấy view trước khi vào sâu · 3',drive),
('Từ cửa vào là bếp chạy dọc tường, bàn ăn bốn người, rồi tới phòng khách thông tầng.',
 'Máy ngang tầm mắt từ cửa vào tới sofa. 3D cần dựng thêm: đi trong căn','BẾP · BÀN ĂN 4 · KHÁCH THÔNG TẦNG','Bước chân nhẹ','Đi vào như khách tới chơi · 2',drive),
('Tầng dưới có hai phòng ngủ, phòng nào cũng có cửa sổ, sau này có em bé hay đón ba mẹ vào vẫn có chỗ.',
 'Hai phòng sáng đèn lần lượt. 3D đã dựng một phần: cảnh B','DƯỚI: 2 PHÒNG NGỦ','Tick mềm','Người xem ướm gia đình mình · 3',drive),
('Lên lửng là phòng ngủ chính có vách kính, góc làm việc, tủ đồ và nhà tắm riêng. Đóng cửa họp online, dưới nhà vẫn sinh hoạt bình thường.',
 'Máy theo cầu thang lên lửng; một người ngồi vào bàn làm việc. 3D cần dựng thêm: thêm người','LỬNG: NGỦ CHÍNH + GÓC LÀM VIỆC','Tick, tiếng bàn phím nhỏ','Tình huống làm việc tại nhà · 4',drive),
('Gió vào phía cửa sổ sông, ra phía lô gia. Máy lùi ra là thấy đường gió đi hết căn.',
 'Dòng gió mảnh chạy xuyên căn, gắn chữ Hình ảnh minh họa. 3D cần dựng thêm: dòng gió','Hình ảnh minh họa','Tiếng gió','Cho thấy cái vô hình · 3',drive),
('Em nói thật, hướng Tây có nắng chiều, mình nên tính rèm hai lớp hoặc kính cản nhiệt ngay từ đầu. Nhà lại bàn giao thô, nên dành thêm một khoản hoàn thiện.',
 'Nắng cam đổ lên sàn, rèm kéo vào; sau đó tường ngăn hạ xuống còn khối trống. 3D cần dựng thêm: đổi nắng, khối trống','NẮNG CHIỀU: RÈM / KÍNH CẢN NHIỆT<br>BÀN GIAO THÔ: CHUẨN BỊ PHÍ HOÀN THIỆN','Hạ nhạc','Nói thật kèm cách xử lý · 3',f'{drive}, {a(DIST,"trang phân phối")}'),
('Dưới nhà có hồ bơi, phòng gym, spa, cà phê và chỗ làm việc chung, trên mái là sân vườn.',
 'Máy đi từ tầng hai lên sân mái. Footage và 3D: phối cảnh chủ đầu tư, 3D sân thượng (chưa rõ đã dựng)','HỒ BƠI · GYM · SPA · CÀ PHÊ<br>SÂN VƯỜN MÁI','Tiếng nước','Xuống tiện ích theo đường đi · 2',drive),
('Quanh đó, cụm nút giao ngay chân cầu đã khởi công, còn Aeon Mall mới ở mức dự kiến. Đây là thông tin hạ tầng, em không hứa tăng giá.',
 'Bản đồ: nút giao sáng nét liền, Aeon nét đứt. 3D cần dựng thêm: bản đồ','NÚT GIAO: ĐÃ KHỞI CÔNG<br>AEON MALL: DỰ KIẾN','Tick','Tách việc đã có với dự kiến · 2',f'{a(NUT,"VietTimes")}, {a(AEON,"Tiền Phong")}'),
('Giá thanh toán sớm sáu phẩy một lăm tỷ áp dụng khi đóng chín mươi lăm phần trăm, chốt muộn nhất ngày hai mươi lăm tháng một.',
 'Cột giá đứng yên. 3D cần dựng thêm: cột giá','6,15 TỶ: ĐÓNG 95%<br>CHẬM NHẤT 25/1/2027','Bass drop','Điều kiện và hạn rõ ràng · 4',f'{poster}, {a(SHEET,"Google Sheet")}'),
('Chưa đóng sớm được thì theo tiến độ không vay là sáu phẩy bốn tám tỷ, có vay là sáu phẩy tám hai.',
 'Ba cột cạnh nhau, giữ ít nhất 4 giây. 3D cần dựng thêm: cột giá','SỚM 6,15 · KHÔNG VAY 6,48 · CÓ VAY 6,82 (TỶ)','Nhạc giữ đều','Khung để chụp màn hình · 3',poster),
('Anh chị để lại số, em gửi bảng tính ba cách thanh toán của đúng căn này, kèm bản vẽ tầng lửng, thuế và phí bảo trì, để mình biết cần sẵn bao nhiêu tiền.',
 'Quay lại góc ngẩng ở cảnh đầu, đèn trong nhà đã lên. 3D cần dựng thêm: cảnh đêm','ĐỂ LẠI SỐ NHẬN BẢNG TÍNH S1.22.31<br><small>Spana Tower, Hòa Xuân, Đà Nẵng</small>','Nhạc rút dần','Vòng về hook, lời mời có lý do · 3','Lời mời'),
]
build('du-an/spana-tower/kich-ban/S1-22-31.html','Kịch bản S1.22.31 - Căn 67 m² làm được hai tầng',
 [['Dạng, tuyến','Chuyển đổi · Sản phẩm · Mặt bằng layout'],['Mood, lối kể','H đi xem căn · đi theo đường vào nhà'],['Người xem','Vợ chồng trẻ mua ở, có người làm việc tại nhà'],['Giọng và hình','Sale nói thẳng, xưng em, gọi anh chị; dọc 9:16, có phụ đề'],['Dữ kiện','67,4 m²; trần 7 m; lửng 47 m² (gợi ý); giá 6,15 / 6,48 / 6,82 tỷ']],
 s1,[LUU_Y,'Tầng lửng theo gợi ý trên bản vẽ, chỉ mang tính tham khảo.'],
 ['A: "S một, hai hai, ba mốt. Sáu mươi bảy mét vuông mà trần cao bảy mét..." (đang dùng)','B: "Sáu mươi bảy mét vuông, mà chỗ ngủ và chỗ làm ở hai tầng riêng." Sửa theo: chữ cảnh đầu đổi thành 67,4 M² · HAI TẦNG (gợi ý), giá chuyển xuống đoạn giá, cảnh cuối giữ nguyên.'],
 ['67 m² mà làm được hai tầng?','Căn góc S1.22.31 trần 7 m tim tường: dưới sinh hoạt, trên ngủ và làm việc theo bản vẽ gợi ý.','Để lại số để nhận bảng tính ba cách thanh toán và bản vẽ.','Lưu ý: '+LUU_Y],
 '#SpanaTower #HoaXuan #CauHoaXuan #Penthouse #CanHoGacLung #LamViecTaiNha',
 COMMON_CHECK+[['Số tự tính','Khoảng 91 triệu/m² (6,15 tỷ chia 67,4 m²) chỉ để sale tham khảo, không đăng']],
 [['Giá 6,15 · 6,48 · 6,82 tỷ; 67,4 m²']+GIA_SRC[1:],CK,TRAN,['Lửng 47 m², bố trí phòng, hướng cửa',drive,'Bản vẽ ghi chỉ tham khảo'],['Tiện ích',drive,'Tài liệu chủ đầu tư, chưa đo thực tế'],NUTS,AEONS],
 [['A','"Trần cao bảy mét"','Lệch nguồn: lấy số trong hợp đồng trước khi thu'],['B','"Cửa sổ phía Tây Bắc quay về sông", "gió vào... ra..."','Suy từ bản vẽ: flycam và đối chiếu'],['C','Nắng chiều, rèm, kính cản nhiệt','Giữ'],['D','Không có phép quy đổi trong lời đọc','Giữ'],['E','Giá, hạn 25/1/2027, tình trạng nút giao, Aeon','Kiểm lại ngày đăng'],['F','"Dưới nhà vẫn sinh hoạt bình thường"','Lời tả tình huống, không cam kết cách âm']])

# ===== 2: S2.22.28 =====
s2=[
('Ba mẹ lớn tuổi ở cùng mà không muốn ông bà leo thang, mời anh chị xem căn S hai, hai hai, hai tám.',
 'Ông bà mở cửa bước vào nhà, cầu thang ở phía sau. 3D cần dựng thêm: đi trong căn, thêm người','S2.22.28<br>ÔNG BÀ Ở TẦNG DƯỚI','Chuông cửa, nhạc ấm','Tình huống thật, mã căn · 5',drive),
('Tầng dưới có hai phòng ngủ nằm phía sông, hai nhà vệ sinh, ông bà sinh hoạt trọn một tầng.',
 'Máy rẽ vào từng phòng. 3D cần dựng thêm: đi trong căn','TẦNG DƯỚI: 2 PHÒNG NGỦ · 2 WC','Bước chân','Trả lời ngay nỗi lo · 4',drive),
('Ngoài phòng là phòng khách đặt được sofa lớn, bàn ăn sáu người và bếp dài, đủ cho bữa cơm cả nhà.',
 'Cả nhà dọn cơm. 3D cần dựng thêm: thêm người','BÀN ĂN 6 · BẾP DÀI','Tiếng bát đũa nhẹ','Bữa cơm ba thế hệ · 2',drive),
('Bản vẽ gợi ý thêm tầng lửng sáu mươi sáu mét, phòng bố mẹ ở đầu tòa có bàn làm việc, bên kia là phòng cho con.',
 'Máy theo cầu thang lên lửng. 3D đã dựng một phần: cảnh D','LỬNG 66 M² (gợi ý)<br>PHÒNG CHÍNH + PHÒNG CON','Tick mềm','Tầng trên có gì · 3',drive),
('Sàn chính chín mươi bảy phẩy ba mét, trần cao bảy mét tính tim tường, nên trên dưới vẫn nhìn thấy nhau.',
 'Căn tách tầng rồi ghép lại, con ở lửng vẫy xuống. 3D đã dựng: cảnh D, 0-3 s','97,3 M² · TRẦN 7 M','Whoosh','Đảo chiều: riêng tư mà vẫn gần · 3',f'{poster}, {a(VNE,"VnExpress")}'),
('Căn đầu tòa có ba mặt cửa. Tây Bắc quay về sông và cầu, Tây Nam có lô gia, Đông Bắc lấy nắng sớm cho phòng.',
 'Ba nón nhìn mở theo lời. 3D cần dựng thêm: nón nhìn','BA MẶT CỬA<br>TÂY BẮC · TÂY NAM · ĐÔNG BẮC','Click mỗi nón','Ba mặt cửa · 4',drive),
('Mở cửa phía sông và lô gia là gió có đường đi qua phòng khách.',
 'Luồng gió mảnh, gắn chữ Hình ảnh minh họa. 3D cần dựng thêm: dòng gió','Hình ảnh minh họa','Tiếng gió','Cho thấy cái vô hình · 3',drive),
('Điểm phải tính là nắng chiều hướng Tây, nên lắp rèm hoặc kính cản nhiệt. Nhà giao thô, gia đình cần thêm tiền hoàn thiện, bù lại làm sẵn được tay vịn, sàn chống trượt cho ông bà.',
 'Nắng cam, rèm kéo; khối trống rồi mọc tay vịn. 3D cần dựng thêm: đổi nắng, khối trống','NẮNG CHIỀU: RÈM / KÍNH CẢN NHIỆT<br>GIAO THÔ: CHUẨN BỊ PHÍ HOÀN THIỆN','Hạ nhạc','Nhược điểm thành việc làm được · 3',f'{drive}, {a(DIST,"trang phân phối")}'),
('Chiều mát, ông bà xuống tầng hai có hồ bơi, phòng tập, spa và phòng cộng đồng, dưới chân nhà là phố shophouse.',
 'Thang máy đi xuống, từng tầng sáng. Footage và 3D: phối cảnh chủ đầu tư (chưa rõ đã dựng)','TIỆN ÍCH TẦNG 2 · SHOPHOUSE','Ding thang máy','Xuống tiện ích theo đường đi · 2',drive),
('Hạ tầng quanh nhà có cụm nút giao chân cầu đã khởi công, Aeon Mall thì mới dự kiến, và em không hứa căn này sẽ tăng giá.',
 'Bản đồ: nét liền và nét đứt. 3D cần dựng thêm: bản đồ','NÚT GIAO: ĐÃ KHỞI CÔNG<br>AEON MALL: DỰ KIẾN','Tick','Tách việc đã có với dự kiến · 2',f'{a(NUT,"VietTimes")}, {a(AEON,"Tiền Phong")}'),
('Giá thanh toán sớm bảy phẩy năm hai tỷ, áp dụng khi đóng chín mươi lăm phần trăm, chậm nhất ngày hai mươi lăm tháng một.',
 'Cột giá đứng yên. 3D cần dựng thêm: cột giá','7,52 TỶ: ĐÓNG 95%<br>CHẬM NHẤT 25/1/2027<br><small>chưa xác nhận VAT</small>','Bass drop','Giá đến sau khi đã xem nhà · 4',f'{poster}, {a(SHEET,"Google Sheet")}'),
('Đóng theo tiến độ, không vay là bảy phẩy chín mốt tỷ, có vay là tám phẩy ba ba.',
 'Ba cột cạnh nhau, giữ ít nhất 4 giây. 3D cần dựng thêm: cột giá','SỚM 7,52 · KHÔNG VAY 7,91 · CÓ VAY 8,33 (TỶ)','Nhạc giữ đều','Khung để chụp màn hình · 3',poster),
('Anh chị để lại số, em gửi mặt bằng hai tầng của đúng căn này để cả nhà chia phòng thử, kèm bảng tính thanh toán, thuế và phí bảo trì.',
 'Mặt bằng trải ra bàn, ba thế hệ cùng chỉ phòng. 3D cần dựng thêm: cảnh bàn ăn','ĐỂ LẠI SỐ NHẬN MẶT BẰNG S2.22.28<br><small>Spana Tower, Hòa Xuân, Đà Nẵng</small>','Nhạc rút dần','Lời mời cho cả nhà · 3','Lời mời'),
]
build('du-an/spana-tower/kich-ban/S2-22-28.html','Kịch bản S2.22.28 - Ông bà ở tầng dưới, khỏi leo thang',
 [['Dạng, tuyến','Chuyển đổi · Sản phẩm · Lý do nên mua'],['Mood, lối kể','I gỡ nỗi lo · từ nỗi lo đến cách giải'],['Người xem','Gia đình ba thế hệ mua ở'],['Giọng và hình','Sale nói thẳng, xưng em, gọi anh chị; dọc 9:16, có phụ đề'],['Dữ kiện','97,3 m²; trần 7 m; lửng 66 m² (gợi ý); giá 7,52 / 7,91 / 8,33 tỷ']],
 s2,[LUU_Y,'Tầng lửng theo gợi ý trên bản vẽ, chỉ mang tính tham khảo.'],
 ['A: "Ba mẹ lớn tuổi ở cùng mà không muốn ông bà leo thang..." (đang dùng)','B: "Bảy phẩy năm hai tỷ thanh toán sớm, căn S hai, hai hai, hai tám có đủ phòng cho ông bà ở tầng dưới." Sửa theo: thêm chữ 7,52 TỶ · giá thanh toán sớm, chưa xác nhận VAT ở cảnh đầu; đoạn giá giữ nguyên để nói điều kiện.'],
 ['Nhà có ông bà, ai cũng ngại cái cầu thang.','Căn S2.22.28 có hai phòng ngủ và hai nhà vệ sinh ở tầng dưới, tầng lửng theo bản vẽ gợi ý dành cho bố mẹ và con.','Để lại số để nhận mặt bằng hai tầng và bảng tính thanh toán.','Lưu ý: '+LUU_Y],
 '#SpanaTower #HoaXuan #CauHoaXuan #Penthouse #GiaDinhBaTheHe #CanGocBaMatThoang',
 COMMON_CHECK+[['An toàn cho người già','Kiểm chiều rộng cửa, ngưỡng cửa, thang máy trên bản vẽ'],['Số tự tính','Khoảng 77 triệu/m² (7,52 tỷ chia 97,3 m²) và hơn 150 m² sử dụng (90,1 + 66) không đăng']],
 [['Giá 7,52 · 7,91 · 8,33 tỷ; 97,3 m²']+GIA_SRC[1:],CK,TRAN,['Lửng 66 m², bố trí phòng, ba mặt cửa',drive,'Bản vẽ ghi chỉ tham khảo'],['Tiện ích',drive,'Tài liệu chủ đầu tư'],NUTS,AEONS],
 [['A','"Trần cao bảy mét"; "làm sẵn được tay vịn, sàn chống trượt"','Lấy số hợp đồng; hỏi quy định hoàn thiện'],['B','"Quay về sông và cầu", "trên dưới vẫn nhìn thấy nhau", "gió có đường đi"','Suy từ bản vẽ: đối chiếu'],['C','Nắng chiều, rèm, kính cản nhiệt','Giữ'],['D','Không có phép quy đổi trong lời đọc','Giữ'],['E','Giá, hạn 25/1/2027, nút giao, Aeon','Kiểm lại ngày đăng'],['F','"Đủ cho bữa cơm cả nhà"','Lời chào hàng, giữ']])
