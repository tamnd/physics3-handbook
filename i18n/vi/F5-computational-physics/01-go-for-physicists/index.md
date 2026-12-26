---
title: Go cho nhà vật lí
source: content/F5-computational-physics/01-go-for-physicists/index.md
source_hash: "a3156619"
translator: agent
reviewed_by: ""
---

::: figure fig:gop-opening {fig=f5-01-opening width=1}
Độ cao của điểm gần Sao Hỏa nhất mà các nhà dẫn đường của tàu Mars Climate Orbiter dự tính, theo ngày trong tháng 9 năm 1999. Lần chỉnh quỹ đạo cuối cùng được lên kế hoạch vào ngày 8 tháng 9, cho độ cao 226 km. Trong tuần trước khi tới nơi vào ngày 23 tháng 9, các ước lượng nằm trong khoảng 150 đến 170 km, và một giờ trước khi tới nơi chúng giảm xuống khoảng 110 km. Một đường nét đứt đánh dấu 80 km, độ cao thấp nhất mà con tàu còn sống sót được. Điểm rỗng là độ cao tìm ra sau khi mất tàu: 57 km.
:::

Ngày 23 tháng 9 năm 1999, tàu Mars Climate Orbiter khởi động động cơ để đi vào quỹ đạo quanh Sao Hỏa. Bốn phút sau nó đi khuất sau hành tinh, sớm hơn dự đoán 49 giây, và không bao giờ liên lạc lại nữa. Sáu ngày sau, người ta tìm ra nguyên nhân [@mcomib1999]. Một chương trình dưới mặt đất ghi xung lượng của các lần đốt động cơ nhỏ theo pound-lực giây. Phần mềm dẫn đường lại đọc chính các số đó theo niutơn giây. Vì thế mỗi lần đốt bị coi là yếu hơn thực tế 4,45 lần. Qua chín tháng, các sai số nhỏ ấy làm lệch quỹ đạo. @fig:gop-opening cho thấy các ước lượng của điểm gần nhất khi chúng tụt dần về độ cao chết người.

Không định luật vật lí nào sai, và không con số nào bị gõ nhầm. Hai chương trình, mỗi cái làm đúng điều tác giả của nó muốn, lại bất đồng về một đơn vị. Không có gì trong chương trình này kiểm tra chương trình kia. Chương này nói về những thói quen bắt được các lỗi như thế trước khi chúng gây hại. Một mô hình trong chương trình cũng là một kiểu phép đo, và các con số của nó cần sự cẩn thận mà Tập F2 dành cho các số đọc. Mỗi con số nên đi kèm một phép kiểm thử sẽ thất bại nếu con số đó sai.

Cuốn sách viết các chương trình bằng Go, một ngôn ngữ biên dịch có ngữ pháp nhỏ và có sẵn công cụ kiểm thử [@donovan2015]. Ta bắt đầu bằng một chương trình in ra thời gian và tốc độ của một quả bóng được thả rơi. Sau đó ta tính từng bước chính chuyển động rơi ấy bằng phương pháp Euler, đặt mã vào một gói, và ghi quỹ đạo ra một tệp. Phần cuối của nửa chương này nói về kiểm thử: so với một đáp số chính xác, với một dung sai suy ra từ phương pháp, và khi chia đôi bước. Nửa sau của chương tìm lỗi, lưu lịch sử của mã, và đo thời gian rơi thật bằng điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- viết, chạy và đọc một chương trình Go tính thời gian và tốc độ rơi, với các số `float64`, `math.Sqrt` và `fmt.Printf`, và đọc thông báo của trình biên dịch khi nó từ chối một dòng;
- viết hàm, vòng lặp và slice, tính từng bước chuyển động rơi bằng phương pháp Euler với một thứ tự cập nhật được nêu rõ, và tìm chỗ các bước chạm đất;
- gán cho hai đơn vị vật lí hai kiểu Go, để trình biên dịch từ chối cộng chúng;
- tách một chương trình thành một gói và một lệnh, trả lỗi về dưới dạng giá trị, đọc cờ dòng lệnh và ghi một bảng theo dạng CSV;
- kiểm thử một hàm với một kết quả chính xác, chọn dung sai từ sai số của phương pháp, kiểm thử nhiều trường hợp từ một bảng, và đo bậc của một phương pháp bằng cách chia đôi bước của nó;
- tìm một lỗi bằng một dòng in hoặc một trình gỡ lỗi, giữ nó ở ngoài bằng một phép kiểm thử hồi quy, và dùng `go vet` cùng một phép đo hiệu năng;
- giữ mã trong git, đọc một phần khác biệt, tìm commit đã làm hỏng một phép kiểm thử bằng phép chia đôi, và ghi lại những gì một lần chạy cần để lặp lại được;
- đo thời gian rơi bằng gia tốc kế của điện thoại và một hàm đã được kiểm thử, và so nó với $\sqrt{2h/g}$ trong phạm vi độ bất định của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng các phương trình rơi tự do (@sec:free-fall), phương pháp Euler cho phương trình bậc nhất (@sec:fod-euler) và phần dư của chuỗi Taylor (@sec:ser-error). Hãy thử các câu hỏi.

::: check chk:gop-ready
1. Một quả bóng được thả từ trạng thái nghỉ ở độ cao $h$, chiều dương hướng lên. Viết $y(t)$ và $v_y(t)$ trong lúc nó rơi, và thời điểm nó chạm đất. (@sec:free-fall)
2. Viết một bước của phương pháp Euler cho $\mathrm{d}y/\mathrm{d}t = f(t, y)$ với bước $\Delta t$. (@sec:fod-euler)
3. Sai số của một bước Euler có bậc $\Delta t^2$. Vì sao sai số tại một thời điểm cố định lại có bậc $\Delta t$? (@sec:fod-euler)
4. Một hàm có $\lvert f''(x) \rvert \le M$ gần $a$. Giá trị $f(a + \delta)$ có thể cách $f(a) + f'(a)\,\delta$ bao xa? (@sec:ser-error)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một chương trình biên dịch được, chạy được và in ra một số có tám chữ số. Bạn tin được bao nhiêu chữ số trong đó? (2) Phương pháp Euler tính từng bước một quả bóng thả từ độ cao 20 m với bước $\Delta t = 0{,}1$ s. Quả bóng tính theo bước chạm đất sớm hay muộn, và khoảng bao nhiêu? (3) Một phép kiểm thử so sánh một thời gian tính được với thời gian chính xác. Dung sai nên là $10^{-12}$ s, $10^{-6}$ s hay một giá trị phụ thuộc vào bước? @sec:gop-first-program, @sec:gop-types-functions và @sec:gop-tests cho câu trả lời, và @exr:gop-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
