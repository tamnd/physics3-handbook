---
title: Ghi chú
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/notes.md
source_hash: "578edf4f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Rankine và việc giữ thăng bằng bằng cách lái.** Xe đạp đang nghiêng dựng lại bằng cách nào? Năm 1869, khi xe đạp còn mới, kĩ sư Rankine đã trả lời câu hỏi này. Việc lái đẩy đường tiếp xúc sang ngang, và chính gia tốc ngang ấy dựng xe thẳng lại. Người đi xe sắp đổ sang trái thì lái sang trái. Bạn cũng giữ cây chổi dựng đứng trên lòng bàn tay theo cách đó, bằng cách đưa tay tới dưới nó. Rankine còn tả động tác đầu tiên khi rẽ: muốn rẽ phải, người đi xe lái sang trái trước [@kooijman2011]. Đây chính là mô hình của @sec:bik-balance-by-steering và việc đánh lái ngược của @sec:bik-turning.

**Các phương trình của xe đạp.** Năm 1899, Whipple và Carvallo, mỗi người một ngả, viết phương trình cho xe đạp gồm bốn vật rắn. Đó là bánh sau, khung cùng người đi xe, phuộc cùng tay lái, và bánh trước. Suốt thế kỉ sau, nhiều tác giả viết lại các phương trình này, và không ít bản có sai sót. Vì thế năm 2007, Meijaard, Papadopoulos, Ruina và Schwab kiểm tra các phương trình bằng những phương pháp độc lập. Họ cũng đưa ra xe đạp chuẩn với đủ mọi số liệu, để người khác đối chiếu phương trình của mình [@meijaard2007].

**Jones và những chiếc xe đạp của ông.** Năm 1970, nhà hoá học David Jones chế tạo nhiều xe đạp để tìm xem điều gì giữ chúng đứng vững. Một chiếc có thêm bánh trước thứ hai quay ngược chiều, để triệt tiêu chuyển động quay của bánh thứ nhất; ông vẫn đi được. Những chiếc khác có khoảng vết khác nhau. Ông thấy người đi xe có thể giữ thăng bằng gần như mọi xe đạp nếu cầm tay lái. Nhưng với khoảng vết âm, ông không thể buông tay mà đi [@jones1970; @meijaard2007].
:::

## Nguồn và tài liệu đọc thêm

- **Đánh lái và đánh lái ngược.** Fajans giải thích việc đánh lái ngược, việc xe đang nghiêng tự lái, và cách đi xe buông tay. Các thí nghiệm của ông người đọc có thể tự làm trên xe đạp [@fajans2000]. Bài báo ngắn và chỉ cần cơ học của M1.
- **Các phương trình của xe đạp.** Meijaard và các đồng nghiệp đưa ra các phương trình tuyến tính và xe đạp chuẩn, kèm tổng quan về lịch sử [@meijaard2007]. Bài báo dài, dùng cơ học vật rắn ở mức một khoá học sau M1.
- **Điều gì giữ xe đạp đứng vững.** Kooijman và các đồng nghiệp mô tả chiếc xe đạp không có con quay hồi chuyển và không có khoảng vết. Nó vẫn tự chạy vững [@kooijman2011]. Phần tài liệu bổ sung của bài giải thích bằng lời việc giữ thăng bằng bằng cách lái, nên là chỗ tốt để bắt đầu. Bài báo của Jones là thí nghiệm kinh điển đầu tiên về các ý tưởng này [@jones1970].
- **Một cuốn sách.** Wilson và Schmidt trình bày vật lí của xe đạp và người đi xe, từ công suất tới việc lái [@wilson2020].

## Giới hạn của mô hình

- **Cú đổ.** @eq:bik-fall và @eq:bik-fall-time cần góc nghiêng nhỏ và khối lượng dồn vào một điểm. Xe đứng yên, tay lái giữ thẳng, và lốp không trượt. Tới góc nghiêng $30°$, phép gần đúng góc nhỏ làm thời gian đổ sai chưa tới một phần trăm. Khối lượng trải rộng làm xe đổ chậm hơn vài phần trăm.
- **Giữ thăng bằng bằng cách lái.** @eq:bik-turn-radius và @eq:bik-steer-lean coi trục lái là thẳng đứng, các góc là nhỏ và việc lái là chậm. Chúng bỏ qua khoảng vết, chuyển động quay của bánh xe và khối lượng của phuộc. @sec:bik-steering-geometry và phần thứ hai của chương sẽ đưa những điều này vào. Quy tắc hai vết bánh đúng tới một phần nhỏ của $w$ khi góc lái nhỏ.
- **Rẽ đều.** @eq:bik-lean cần khúc rẽ đều trên mặt phẳng, lốp mỏng và $R$ lớn hơn nhiều so với $h$. Nó cho góc nghiêng của đường nối tới khối tâm chung, không phải góc nghiêng của khung. Nó bỏ qua các mômen lực do bánh xe quay. Lốp rộng cần nghiêng thêm một chút.
- **Ma sát.** @eq:bik-lean-limit và @eq:bik-min-radius lấy cùng một hệ số ma sát nghỉ cho cả hai bánh, không phanh và không đạp mạnh. Giá trị $0{,}8$ là giá trị mô hình cho nhựa đường khô; mặt đường ướt, bẩn hay mòn cho giá trị nhỏ hơn. Bàn đạp hay khung xe có thể chạm đất trước.
- **Khoảng vết.** @eq:bik-trail và @eq:bik-normal-trail đúng với lốp mỏng, khi xe thẳng đứng và bánh hướng thẳng về phía trước. @eq:bik-steer-torque cũng cần bánh hướng thẳng, và bỏ qua mômen do trọng lượng của phuộc và tay lái. Để các mômen triệt tiêu nhau khi rẽ đều, ma sát phải chia cho hai bánh theo tỉ lệ tải trọng.

## Ứng dụng ngày nay

- **Thiết kế khung.** Nhà sản xuất xe đạp chọn trước khoảng vết. Họ chọn góc cổ lái, độ lệch phuộc và cỡ bánh cùng lúc để đạt khoảng vết ấy. Xe đạp đường trường có khoảng vết vài xentimét; xe đạp địa hình có góc cổ lái nhỏ hơn và khoảng vết dài hơn.
- **Đào tạo người lái.** Các khoá học lái xe máy dạy đánh lái ngược một cách có chủ ý. Ở tốc độ cao, đẩy nhẹ tay lái là cách nhanh nhất để bắt đầu rẽ hay để lách tránh chướng ngại vật.
- **Đường xe đạp và đường đua.** Trên đường dành cho xe đạp, bán kính nhỏ nhất của khúc cua được tính từ tốc độ thiết kế và mặt đường ướt (@eq:bik-min-radius). Đường đua xe đạp làm nghiêng mặt đường ở các khúc cua, để người đua ở tốc độ thi đấu đứng vuông góc với mặt đường.
- **Kiểm tra các phương trình.** Kĩ sư viết chương trình mô phỏng chuyển động của xe đạp và xe máy. Họ đối chiếu chương trình với xe đạp chuẩn của Meijaard và các đồng nghiệp [@meijaard2007].

## Thảo luận

1. Một người bạn nói xe đạp đứng vững vì bánh xe là những con quay hồi chuyển. Thời gian đổ trong @ex:bik-fall nói gì về việc phải chỉnh nhanh đến đâu? Mô hình của @sec:bik-balance-by-steering dùng gì thay cho con quay?
2. Vì sao xe đạp khó giữ thăng bằng ở tốc độ đi bộ mà dễ ở $\qty{20}{km/h}$? Hãy dùng góc lái giữ nguyên góc nghiêng, $\const{g}w\phi/v^2$.
3. Nhiều người nói họ rẽ bằng cách nghiêng người chứ không bằng cách lái. Theo @sec:bik-turning, họ đã làm gì mà không biết?
4. Hãy nhìn phuộc trước của chiếc xe đạp gần bạn. Trục bánh có nằm trước trục lái không? Hãy ước lượng góc cổ lái, độ lệch phuộc, rồi khoảng vết.

Làm cho bạn xem: đi bộ cạnh chiếc xe đạp và chỉ giữ nó ở yên xe. Vừa đi vừa nghiêng xe nhẹ sang một bên, và bảo bạn mình nhìn bánh trước. Bánh trước quay vào phía nghiêng, và xe rẽ về phía đó. Rồi hãy giải thích bằng @eq:bik-steer-torque.

## Đi tiếp đến đâu

Khi nào xe đạp không người lái tự đứng vững? Phần thứ hai của chương này sẽ tìm câu trả lời. Nó hỏi chuyển động quay của bánh trước và khoảng vết góp phần gì, và gặp chiếc xe đạp không có cả hai. Chuyển động quay của bánh xe dùng mômen động lượng và tuế sai ở chương 9 của M1 (@eq:precession-rate). Phần thứ hai cũng tìm công suất để chạy ở một tốc độ, và cú dừng gấp nhất trước khi xe lật qua bánh trước. Bài thực hành đẩy chiếc xe không người lái ở năm tốc độ. Về sau, ma sát của @sec:bik-turning trở lại trong chương 12. Ở đó nó quyết định quãng đường dừng của ô tô hay xe máy trên đường khô và đường ướt.
