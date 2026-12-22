---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/summary.md
source_hash: "7b928846"
translator: agent
reviewed_by: ""
---

- Một số đọc là một giá trị trong danh sách mà một dụng cụ có thể hiển thị; đằng sau nó là một khoảng các giá trị đều cho cùng số đọc đó. Một cái thước, một thước cặp và một chiếc điện thoại đọc một đồng xu với các khoảng có độ rộng khác nhau tới 100 lần.
- Độ phân giải $\delta x$ là thay đổi nhỏ nhất của đại lượng làm thay đổi số đọc. Phép làm tròn để lại nửa độ rộng $a = \delta x/2$ quanh số đọc. Phép cắt bỏ để lại nó quanh $r + \delta x/2$, nên số đọc cần số hiệu chính $+\delta x/2$. Trên một thang đo kim, nửa độ rộng là một phán đoán, được nới rộng bởi các vạch và bởi thị sai.
- Độ bất định chuẩn là độ bất định viết dưới dạng một độ lệch chuẩn. Nếu giá trị chắc chắn nằm trong một khoảng có tâm ở số đọc và không có gì ưu tiên phần nào của khoảng, phân bố là hình chữ nhật và $u = a/\sqrt{3}$. Khi đó $\pm u$ chứa 57,7 phần trăm, không phải 68 phần trăm.
- Hiệu của hai số đọc làm tròn độc lập có phân bố tam giác, với $u = a_\mathrm{T}/\sqrt{6}$ và $a_\mathrm{T} = 2a$. Một dao động hình sin được đọc vào một lúc không liên quan có phân bố hình chữ U, với $u = a/\sqrt{2}$. Một giấy chứng nhận nêu $U$ và $k$ cho $u = U/k$.
- Hiệu chuẩn so sánh một dụng cụ với các chuẩn. Số hiệu chính $C$ là trừ sai số chỉ thị, $y = r + C$, và $u^2(y) = u^2(r) + u^2(C)$ với ba điều kiện. Hai sai số phải độc lập, số đọc phải gần một điểm hiệu chuẩn, và dụng cụ không thay đổi. Một sai số cho phép lớn nhất giới hạn cả một cấp chính xác và chỉ cho một hình chữ nhật, không có số hiệu chính.
- Một đánh giá loại B tìm một độ bất định chuẩn từ hiểu biết thay vì từ các số đọc lặp lại: các biên, dạng phân bố, số chia, và ghi lại mỗi lựa chọn. Nếu nó đáng tin đến một lượng tương đối $\Delta u/u$, nó có khoảng $\tfrac12 (\Delta u/u)^{-2}$ bậc tự do.
- Một chiếc điện thoại lấy mẫu với tần số $f_\mathrm{s}$, cách nhau $\Delta t = 1/f_\mathrm{s}$. Một chu kì tìm từ $N$ chu kì có $u(T) = \Delta t/(N\sqrt{6})$ với ba điều kiện. Nhiễu phải nhỏ so với độ sụt của tín hiệu trong một chu kì lấy mẫu, chu kì không phải là một số nguyên lần chu kì lấy mẫu, và pha không biết được. Khi nhiễu quyết định, tần số nhanh hơn lại tệ hơn. Thời gian lấy từ các dấu thời gian, không từ tần số danh nghĩa.
- Trong bài thực hành mô phỏng, chu kì của lò xo là 0,8110(4) s ở 50 Hz, nơi việc lấy mẫu quyết định, và 0,8115(8) s ở 200 Hz, nơi nhiễu quyết định. Hai kết quả tương thích.
- Cần tránh sáu quan niệm sai. Một số đọc không bất định bằng độ chia nhỏ nhất, cũng không bằng nửa độ chia, và một màn hiển thị số không chính xác tuyệt đối. Loại B không phải là phỏng đoán, không phải mọi phân bố đều là chuẩn, và tần số nhanh hơn không phải lúc nào cũng tốt hơn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r$ | một số đọc của một dụng cụ | @sec:ins-resolution |
| $\delta x$ | độ phân giải của một dụng cụ, bước của màn hiển thị | @sec:ins-resolution |
| $a$ | nửa độ rộng của khoảng đằng sau một số đọc | @sec:ins-resolution |
| $u$ | một độ bất định chuẩn | @sec:ins-rectangular |
| $p(x)$ | một mật độ xác suất | @sec:ins-rectangular |
| $a_\mathrm{T}$ | nửa độ rộng của một phân bố tam giác | @sec:ins-other-shapes |
| $U$ | một độ bất định mở rộng từ một giấy chứng nhận | @sec:ins-other-shapes |
| $k$ | một hệ số phủ | @sec:ins-other-shapes |
| $C$ | một số hiệu chính | @sec:ins-calibration |
| $y$ | một kết quả đã hiệu chính | @sec:ins-calibration |
| $a_0$ | thành phần hằng số của sai số cho phép lớn nhất của một thước cuộn | @sec:ins-calibration |
| $b_0$ | thành phần theo chiều dài của sai số cho phép lớn nhất của một thước cuộn | @sec:ins-calibration |
| $\nu$ | số bậc tự do của một độ bất định | @sec:ins-type-b |
| $f_\mathrm{s}$ | một tần số lấy mẫu | @sec:ins-clock-sampling |
| $\Delta t$ | một chu kì lấy mẫu | @sec:ins-clock-sampling |
| $N$ | số chu kì được đo thời gian một lần | @sec:ins-clock-sampling |
| $A$ | biên độ của một gia tốc | @sec:ins-clock-sampling |
| $\omega$ | một tần số góc | @sec:ins-clock-sampling |
| $\sigma$ | nhiễu RMS của một cảm biến | @sec:ins-clock-sampling |
| $\delta$ | nửa độ rộng của một thời điểm đỉnh do nhiễu đặt ra | @sec:ins-clock-sampling |
| $T$ | một chu kì | @sec:ins-clock-sampling |
