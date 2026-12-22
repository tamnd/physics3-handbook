---
title: Ghi chú
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/notes.md
source_hash: "0858ddbc"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Rankine và việc giữ thăng bằng bằng cách lái.** Năm 1869, khi xe đạp còn mới, kĩ sư Rankine viết rằng một chiếc xe đạp đang chuyển động mà bị nghiêng được đưa trở lại thẳng đứng chủ yếu nhờ gia tốc ngang của đường tiếp xúc, do việc đánh lái tạo ra. Một người đi xe bị đổ sang trái thì đánh lái sang trái, như một cây chổi dựng đứng trên bàn tay được giữ thăng bằng bằng cách đưa bàn tay tới dưới nó. Rankine cũng mô tả động tác đầu tiên của một lần rẽ: để rẽ phải, trước hết người đi xe đánh lái sang trái [@kooijman2011]. Đây là mô hình của @sec:bik-balance-by-steering và việc đánh lái ngược của @sec:bik-turning.

**Các phương trình của xe đạp.** Năm 1899, Whipple và Carvallo, mỗi người độc lập, viết các phương trình của một chiếc xe đạp gồm bốn vật rắn: bánh sau, khung cùng với người đi xe, phuộc cùng với tay lái, và bánh trước. Trong thế kỉ sau đó nhiều tác giả viết các phương trình như vậy, và nhiều phiên bản có sai sót. Năm 2007, Meijaard, Papadopoulos, Ruina và Schwab kiểm tra các phương trình bằng các phương pháp độc lập và đưa ra một xe đạp chuẩn với đầy đủ các số liệu của nó, để những người khác có thể kiểm tra các phương trình của chính họ với nó [@meijaard2007].

**Jones và các chiếc xe đạp của ông.** Năm 1970, nhà hoá học David Jones chế tạo các chiếc xe đạp để tìm điều gì giữ chúng đứng vững. Một chiếc có thêm một bánh trước thứ hai quay theo chiều ngược lại, để triệt tiêu sự quay của bánh thứ nhất; ông vẫn đi được nó. Những chiếc khác có các khoảng vết khác nhau. Ông thấy rằng một người đi xe có thể giữ thăng bằng gần như bất kì chiếc xe đạp nào bằng tay, nhưng ông không thể đi một chiếc có khoảng vết âm mà không cầm tay lái [@jones1970; @meijaard2007].
:::

## Nguồn và tài liệu đọc thêm

- **Đánh lái và đánh lái ngược.** Fajans giải thích việc đánh lái ngược, việc tự lái của một chiếc xe đạp đang nghiêng và việc đi xe không cầm tay lái, với các thí nghiệm đơn giản mà người đọc có thể làm trên một chiếc xe đạp [@fajans2000]. Bài báo ngắn và chỉ cần cơ học của M1.
- **Các phương trình của xe đạp.** Meijaard và các đồng nghiệp đưa ra các phương trình tuyến tính của xe đạp, xe đạp chuẩn và một tổng quan về lịch sử [@meijaard2007]. Bài báo dài và dùng cơ học vật rắn ở mức của một khoá học sau M1.
- **Điều gì giữ một chiếc xe đạp đứng vững.** Kooijman và các đồng nghiệp mô tả chiếc xe đạp không có con quay hồi chuyển và không có khoảng vết mà vẫn tự chạy vững [@kooijman2011]. Phần tài liệu bổ sung của bài báo giải thích việc giữ thăng bằng bằng cách lái bằng lời, và là một chỗ tốt để bắt đầu. Bài báo của Jones là thí nghiệm kinh điển đầu tiên về các ý tưởng này [@jones1970].
- **Một cuốn sách.** Wilson và Schmidt trình bày vật lí của xe đạp và người đi xe của nó, từ công suất tới việc đánh lái [@wilson2020].

## Giới hạn của mô hình

- **Cú đổ.** @eq:bik-fall và @eq:bik-fall-time cần một góc nghiêng nhỏ, khối lượng tập trung tại một điểm, một xe đạp đứng yên với tay lái được giữ thẳng và lốp không trượt. Tới góc nghiêng $30°$, phép gần đúng góc nhỏ gây sai số nhỏ hơn một phần trăm trong thời gian đổ. Một khối lượng trải rộng làm cú đổ chậm hơn vài phần trăm.
- **Giữ thăng bằng bằng cách lái.** @eq:bik-turn-radius và @eq:bik-steer-lean coi trục lái là thẳng đứng, các góc là nhỏ và việc đánh lái là chậm. Chúng bỏ qua khoảng vết, sự quay của các bánh xe và khối lượng của phuộc, những điều mà @sec:bik-steering-geometry và phần thứ hai của chương đưa vào. Quy tắc của hai vết đúng tới một phần nhỏ của $w$ với các góc lái nhỏ.
- **Lần rẽ đều.** @eq:bik-lean cần một lần rẽ đều trên mặt đất phẳng, lốp mỏng và $R$ lớn hơn nhiều so với $h$, và nó cho góc nghiêng của đường thẳng tới khối tâm chung, không phải của khung. Nó bỏ qua các mômen lực do sự quay của các bánh xe. Một lốp rộng cần nghiêng nhiều hơn một chút.
- **Lực ma sát.** @eq:bik-lean-limit và @eq:bik-min-radius lấy một hệ số ma sát nghỉ chung cho cả hai bánh, không phanh và không đạp mạnh. Giá trị $0{,}8$ là một giá trị mô hình cho nhựa đường khô; các mặt đường ướt, bẩn hay mòn cho giá trị nhỏ hơn. Một bàn đạp hay khung xe có thể chạm mặt đường trước.
- **Khoảng vết.** @eq:bik-trail và @eq:bik-normal-trail đúng với một lốp mỏng khi xe đạp thẳng đứng và bánh xe hướng thẳng về phía trước. @eq:bik-steer-torque cũng cần bánh xe hướng thẳng về phía trước, và nó bỏ qua mômen lực của trọng lượng của phuộc và tay lái. Việc các mômen lực triệt tiêu nhau trong một lần rẽ đều cần lực ma sát chia giữa hai bánh theo tỉ lệ của tải trọng của chúng.

## Ứng dụng ngày nay

- **Thiết kế khung.** Các nhà sản xuất xe đạp chọn góc cổ lái, độ lệch phuộc và cỡ bánh xe cùng nhau, để đặt khoảng vết. Xe đạp đường trường có khoảng vết vài xentimét; xe đạp cho địa hình gồ ghề có góc cổ lái nhỏ hơn và khoảng vết dài hơn.
- **Đào tạo người đi xe.** Các khoá học cho người đi xe xe máy dạy đánh lái ngược một cách có chủ đích, vì ở tốc độ cao một cú đẩy vào tay lái là cách nhanh nhất để bắt đầu một lần rẽ hay để lái tránh một chướng ngại vật.
- **Đường dành cho xe đạp và đường đua.** Bán kính nhỏ nhất của một khúc cua suy ra từ tốc độ thiết kế và lực ma sát của một mặt đường ướt, như trong @eq:bik-min-radius. Các đường đua xe đạp làm mặt đường nghiêng ở các khúc cua để người đi xe ở tốc độ đua đứng vuông góc với mặt đường.
- **Kiểm tra các phương trình.** Các kĩ sư viết chương trình cho chuyển động của xe đạp và xe máy kiểm tra chúng với xe đạp chuẩn của Meijaard và các đồng nghiệp [@meijaard2007].

## Thảo luận

1. Một người bạn nói rằng một chiếc xe đạp đứng vững vì các bánh xe của nó là các con quay hồi chuyển. Thời gian đổ của @ex:bik-fall nói gì về tốc độ của một lần điều chỉnh, và mô hình của @sec:bik-balance-by-steering dùng gì thay cho con quay hồi chuyển?
2. Vì sao một chiếc xe đạp khó giữ thăng bằng ở tốc độ đi bộ và dễ giữ thăng bằng ở $\qty{20}{km/h}$? Hãy dùng góc lái giữ một góc nghiêng, $\const{g}w\phi/v^2$.
3. Nhiều người đi xe nói rằng họ rẽ bằng cách nghiêng, không phải bằng cách đánh lái. Theo @sec:bik-turning, họ làm gì mà không biết?
4. Hãy nhìn phuộc trước của một chiếc xe đạp gần bạn. Trục bánh có ở phía trước trục lái không? Hãy ước lượng góc cổ lái và độ lệch, và khoảng vết.

Chỉ cho một người bạn: đi bộ bên cạnh một chiếc xe đạp và chỉ giữ nó ở yên xe. Nghiêng nó một chút sang một bên trong khi bạn đi, và hãy bảo bạn của bạn quan sát bánh trước trước khi bạn giải thích bằng @eq:bik-steer-torque. Bánh xe quay vào chiều nghiêng và xe đạp rẽ về phía đó.

## Đi tiếp đến đâu

Phần thứ hai của chương này tìm khi nào một chiếc xe đạp không có người đi xe tự đứng vững, sự quay của bánh trước và khoảng vết thêm gì vào điều này, và chiếc xe đạp không có cả hai thứ đó. Nó cũng tìm công suất để đi ở một tốc độ và lần dừng gấp nhất trước khi xe đạp lật qua bánh trước, và một bài thực hành đẩy một chiếc xe đạp không có người đi xe ở năm tốc độ. Sự quay của các bánh xe dùng mômen động lượng và tuế sai của chương 9 tập M1 (@eq:precession-rate). Lực ma sát của @sec:bik-turning trở lại trong chương 12, trong quãng đường dừng của một ô tô hay một xe máy trên đường khô và đường ướt.
