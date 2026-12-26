---
title: Các số trong máy tính
source: content/F5-computational-physics/02-numbers-in-a-computer/index.md
source_hash: "e92bfb8d"
translator: agent
reviewed_by: ""
---

::: figure fig:flt-opening {fig=f5-02-opening width=1}
Đồng hồ của khẩu đội Patriot ở Dhahran theo số giờ nó đã chạy liên tục không khởi động lại [@gao1992]. (a) Sai số của thời gian. Các chấm là số liệu của bảng trong báo cáo GAO. Đường thẳng đếm số phần mười giây và nhân số đếm với phần bị bỏ đi khi cắt 1/10 sau 23 chữ số nhị phân. Nó đi qua mọi chấm, đúng tới bốn chữ số thập phân được in. (b) Độ dịch của cổng cự li mà báo cáo cho với cùng số giờ. Số liệu từ Israel cho thấy độ dịch 20 phần trăm sau 8 giờ. Ở 50 phần trăm, sau khoảng 20 giờ, hệ thống không còn bám được một tên lửa Scud đang lao tới. Ngày 25 tháng 2 năm 1991, khẩu đội đã chạy khoảng 100 giờ.
:::

Ngày 25 tháng 2 năm 1991, một tên lửa Scud rơi trúng một doanh trại quân đội ở Dhahran, Ả Rập Xê Út, làm chết 28 binh sĩ Mỹ. Khẩu đội Patriot bảo vệ khu vực đó đã không bám được nó. Một năm sau, một báo cáo của Văn phòng Kế toán Tổng hợp Hoa Kỳ (GAO) tìm ra nguyên nhân [@gao1992]. Khẩu đội đã chạy liên tục hơn 100 giờ mà không khởi động lại. Máy tính của nó đếm thời gian theo phần mười giây, dưới dạng một số nguyên. Để đoán trước tên lửa Scud sẽ ở đâu, nó đổi số đếm ra giây bằng cách nhân với 1/10. Nó giữ 1/10 trong một thanh ghi 24 bit.

Trong hệ nhị phân, 1/10 không bao giờ dừng: $0{,}000110011001100\dots$, với nhóm 0011 lặp lại mãi. Một thanh ghi 24 bit giữ vài chữ số và bỏ phần còn lại. Phần bị bỏ nhỏ hơn $10^{-7}$, nhưng cứ mỗi phần mười giây nó lại mất một lần. Sau 100 giờ, đồng hồ chậm 0,34 s. Một tên lửa Scud bay với tốc độ khoảng 1700 m/s, nên trong thời gian đó nó đi được hơn nửa kilômét. Vì thế máy tính tìm mục tiêu ở sai chỗ trên bầu trời. @fig:flt-opening cho thấy sai số tăng theo thời gian khẩu đội đã chạy. Chương trình đã sửa tới Dhahran ngày 26 tháng 2, muộn một ngày.

Phép tính của Patriot không hề cẩu thả. Mỗi bước đều đúng tới một đơn vị ở chữ số cuối của thanh ghi, và sai số của một bước quá nhỏ để nhận ra. Nó gây hại vì được lặp lại hàng triệu lần theo cùng một chiều. Chương này nói về những sai số như thế. Máy tính lưu số nguyên và số thực bằng một số bit cố định. Số nguyên có thể bị tràn. Số thực bị làm tròn ở mỗi bước. Trước hết ta xem một số `float64` được lưu thế nào và các số lân cận của nó cách nhau bao xa. Sau đó ta theo dõi sai số làm tròn qua một tổng một triệu số hạng. Ta tìm xem khi nào nó lớn dần, khi nào nó tự triệt tiêu trung bình. Nửa sau của chương bàn về sự triệt tiêu và các đơn vị rút gọn, rồi trở lại đồng hồ của Patriot trong một bài thực hành.

## Mục tiêu

Sau chương này bạn có thể:

- viết một số nguyên trong hệ nhị phân, nêu khoảng của `int16` và `int64`, và nói Go làm gì khi một số ra ngoài khoảng đó;
- đọc các trường của một `float64`, nêu khoảng cách tới số lân cận, epsilon máy $\epsilon_\mathrm{m} = 2^{-52}$ và khoảng giá trị, và nói số thập phân nào chính xác;
- chặn sai số của một phép tính và của một tổng, sắp thứ tự các số hạng của một tổng, và dùng tổng bù của Kahan;
- nhận ra khi nào sai số làm tròn cộng dồn như một bước ngẫu nhiên và khi nào nó cộng dồn theo một chiều;
- tìm những chữ số bị mất khi trừ hai số gần nhau, và viết lại một công thức để nó không mất chữ số nào;
- chọn đơn vị rút gọn cho một mô hình, và nói chúng sửa được gì, không sửa được gì.

## Bạn đã sẵn sàng chưa?

Chương này dùng phân bố chữ nhật của sai số làm tròn (@sec:ins-rectangular) và định luật lan truyền cho các đầu vào độc lập (@sec:prp-law). Nó cũng dùng các lũy thừa của 2. Hãy thử các câu hỏi.

::: check chk:flt-ready
1. Một màn hình làm tròn số đọc tới 0,01 s gần nhất. Việc làm tròn thêm vào độ bất định chuẩn bao nhiêu? (@sec:ins-rectangular)
2. Các sai số $e_1, \dots, e_n$ độc lập, mỗi sai số có trung bình bằng không và độ lệch chuẩn $\sigma$. Độ lệch chuẩn của tổng của chúng là bao nhiêu? (@sec:prp-law)
3. Viết 13 và 0,375 trong hệ nhị phân.
4. Số $2^{53}$ có bao nhiêu chữ số thập phân?
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một chương trình cộng 0,1 vào một tổng mười lần, bắt đầu từ 0. Nó có được đúng 1 không? (2) Một tổng một triệu số gần 0,5 được tính bằng `float64`, mỗi bước đều làm tròn. Sai số của nó gần $10^{-16}$, $10^{-8}$ hay $10^{-5}$ hơn? (3) Nên cộng các số hạng của $\sum 1/k^2$ từ số lớn nhất trở xuống hay từ số nhỏ nhất trở lên? @sec:flt-floats và @sec:flt-roundoff cho câu trả lời, và @exr:flt-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
