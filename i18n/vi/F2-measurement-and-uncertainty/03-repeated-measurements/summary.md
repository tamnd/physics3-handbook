---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/summary.md
source_hash: "c317e49c"
translator: agent
reviewed_by: ""
---

- Các số đọc lặp lại bị tản vì một số sai số thay đổi từ số đọc này sang số đọc khác. Trong một lần bấm giờ bằng tay, hai cú bấm quyết định, khoảng 0,07 s so với độ phân giải 0,01 s. Điều kiện lặp lại giữ nguyên quy trình, người đo, hệ đo và địa điểm; điều kiện tái lập cho phép một số yếu tố thay đổi, và độ trải khi đó tăng lên. Hãy vẽ các số đọc theo thứ tự và dưới dạng biểu đồ chấm trước khi tính bất cứ điều gì.
- Giá trị trung bình $\bar{q}$ là ước lượng. Nó làm cho tổng bình phương các độ lệch nhỏ nhất, $S(c) = S(\bar{q}) + n(c - \bar{q})^2$, với mọi danh sách số. Trung vị thay đổi ít khi một số đọc hỏng: một lần lỡ bấm dừng làm trung bình của mười lần bấm giờ dịch 0,10 s và trung vị dịch 0,015 s.
- Độ lệch chuẩn thực nghiệm $s(q_k)$ dùng số chia $n - 1$, vì giá trị trung bình dùng hết một trong $n$ bậc tự do; khi đó $s^2$ đúng về trung bình. Nó ước lượng độ trải $\sigma$ của các số đọc đơn lẻ và ổn định dần, chứ không giảm, khi $n$ tăng. Với các sai số chuẩn, nó được biết đến khoảng $1/\sqrt{2(n - 1)}$.
- Độ lệch chuẩn của giá trị trung bình là $s(\bar{q}) = s/\sqrt{n}$ nếu các số đọc độc lập, đến từ một phân bố, và tản nhiều hơn độ phân giải. Một sàn do độ phân giải, một độ trôi, hay một hệ số tương quan $\rho$ làm quy luật ngừng đúng. Với tương quan đều nhau, phương sai của giá trị trung bình tiến tới $\rho\sigma^2$. Một lần bấm giờ mười dao động tốt hơn mười lần bấm giờ một dao động $\sqrt{10}$ lần. Trung bình của mười thời gian vòng bằng nó, vì các vòng kề nhau có tương quan $-1/2$.
- Một đánh giá loại A lấy $u(\bar{q}) = s(\bar{q})$ với $\nu = n - 1$. Nó chỉ bao gồm các sai số đã thay đổi trong lúc bạn lặp lại; các sai số mà mọi số đọc cùng chịu cần các thành phần loại B.
- 29 giá trị mật độ Trái Đất của Cavendish cho $5{,}448(41)$. 23 giá trị đo với sợi dây thứ hai cho $5{,}483(40)$, cách giá trị hiện đại 5,513 chưa đến một độ bất định chuẩn. Giá trị thứ ba của ông là một lỗi in làm trung bình của ông dịch 0,035.
- Trong bài thực hành mô phỏng, hai mươi lần bấm giờ một dao động cho chu kì 1,797(16) s, và hai mươi lần bấm giờ mười dao động cho 1,7974(14) s. Kết quả này cách giá trị 1,7952(2) s của điện thoại 1,5 độ bất định chuẩn, nên hai kết quả tương thích.
- Cần tránh sáu quan niệm sai: $s$ không giảm theo $n$, và độ bất định của một giá trị trung bình có một sàn. Không bỏ các số đọc ở xa khi chưa tìm ra nguyên nhân, và $n - 1$ có ý nghĩa khi $n$ nhỏ. Độ trải của các số đọc không phải là độ bất định của giá trị trung bình, và việc lặp lại không loại bỏ các sai số chung.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q_k$ | số đọc thứ $k$ trong $n$ số đọc lặp lại | @sec:rep-mean |
| $n$ | số các số đọc | @sec:rep-mean |
| $\bar{q}$ | giá trị trung bình của các số đọc | @sec:rep-mean |
| $S(c)$ | tổng bình phương các độ lệch so với một giá trị thử $c$ | @sec:rep-mean |
| $s(x)$ | độ lệch chuẩn thực nghiệm của $x$, như $s(q_k)$ của các số đọc đơn lẻ và $s(\bar{q})$ của giá trị trung bình | @sec:rep-standard-deviation |
| $\sigma$ | độ lệch chuẩn của phân bố các số đọc | @sec:rep-standard-deviation |
| $\mu$ | tâm của phân bố các số đọc | @sec:rep-standard-deviation |
| $\nu$ | số bậc tự do, ở đây là $n - 1$ | @sec:rep-standard-deviation |
| $\rho$ | hệ số tương quan của hai số đọc | @sec:rep-standard-error |
| $\sigma_\mathrm{c}$ | độ lệch chuẩn của sai số của một cú bấm | @sec:rep-standard-error |
| $b$ | một sai số chung của mọi lần bấm giờ | @sec:rep-pendulum-timing-lab |
