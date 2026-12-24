---
title: Chữ số, làm tròn và kết quả được viết ra
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/03-rpt-rounding.md
source_hash: "9d2b26eb"
translator: agent
reviewed_by: ""
---

Máy tính cho bài thực hành của Chương 12 độ bất định chuẩn 0,014312944 m/s². Bao nhiêu chữ số trong đó có nghĩa? Câu trả lời đến từ độ bất định của độ bất định.

## Một độ bất định được biết rõ đến đâu

Một độ lệch chuẩn từ $n$ số đọc tản mạn từ bộ số đọc này sang bộ số đọc khác. Với sai số Gauss, độ lệch chuẩn tương đối của nó gần bằng
$$ \frac{\sigma(s)}{\langle s \rangle} \approx \frac{1}{\sqrt{2\nu}} , \qquad \nu = n - 1 . $$ {#eq:rpt-uu}
GUM lập bảng các giá trị chính xác: 76 phần trăm với hai số đọc, 36 với năm, 24 với mười và 10 với năm mươi [@jcgm2008gum]. @fig:rpt-uu cho thấy chúng bên cạnh @eq:rpt-uu. Công thức Welch-Satterthwaite được dựng sao cho cùng hệ thức đó đúng cho $u_\mathrm{c}$ với $\nu_\mathrm{eff}$ thay cho $\nu$. Vậy cột mốc, với $\nu_\mathrm{eff} = 273$, biết $u_\mathrm{c}$ của nó tới khoảng $1/\sqrt{546}$, tức 4,3 phần trăm. Mười số đọc biết $u$ của chúng tới khoảng một phần tư.

::: figure fig:rpt-uu {fig=f2-13-uu width=1}
Độ lệch chuẩn tương đối của một độ lệch chuẩn $s$, theo số số đọc $n$ trên một trục logarit từ 2 đến 100. Đường liền là giá trị chính xác với sai số Gauss. Đường nét đứt là phép gần đúng $1/\sqrt{2(n-1)}$, nằm thấp hơn nó một chút khi $n$ nhỏ. Các chấm đánh dấu các giá trị của bảng GUM: 0,76 tại $n = 2$; 0,36 tại 5; 0,24 tại 10 và 0,10 tại 50.
:::

## Hai chữ số có nghĩa

Vậy chữ số thứ ba của một độ bất định là nhiễu, và thường cả chữ số thứ hai cũng thế. GUM cho quy tắc: nêu $u_\mathrm{c}$ và $U$ với nhiều nhất hai chữ số có nghĩa [@jcgm2008gum]. Hai chữ số chứ không phải một, vì làm tròn tới một chữ số có thể làm $u$ thay đổi một phần ba. Làm tròn 0,15 cho 0,1 hoặc 0,2. Hai chữ số làm nó thay đổi nhiều nhất 5 phần trăm, ít hơn độ bất định của chính nó trong hầu hết mọi bảng ngân sách. GUM cho phép làm tròn lên thay vì làm tròn tới chữ số gần nhất, như 10,47 mΩ thành 11 mΩ. Nhưng lẽ thường vẫn làm tròn 28,05 kHz xuống 28 kHz.

Sau đó giá trị được làm tròn tới cùng vị trí thập phân với độ bất định của nó. Ví dụ của GUM có $y = \qty{10.05762}{\ohm}$ với $u_\mathrm{c} = 27$ mΩ, nên $y$ trở thành $\qty{10.058}{\ohm}$. Một hệ số tương quan có độ lớn gần 1 được ba chữ số. Lí do là $r = 0{,}99$ và $r = 0{,}999$ cho các độ bất định của một hiệu khác nhau 3,2 lần [@jcgm2008gum]. CODATA in các hệ số tương quan của mình với năm chữ số, và Chương 7 đã cho thấy ngay cả những chữ số đó cũng có thể quyết định độ bất định của một tỉ số (@sec:cov-codata). Hai kết quả có chung đầu vào được báo cáo mỗi kết quả với $u$ của nó, cùng với hệ số tương quan của chúng. Con lắc và viên bi của Chương 12 có chung cấp chính xác của thước dây, và hệ số tương quan của chúng là $r = 0{,}051$.

::: example ex:rpt-lab-digits (Viết kết quả của bài thực hành)
Bài thực hành của Chương 12 cho $g = \qty{9.822150034}{m/s^2}$ với $u_\mathrm{c} = \qty{0.014312944}{m/s^2}$. Hãy viết nó với một độ bất định mở rộng cho $k = 2$, và theo cách viết gọn.

*Mở rộng trước.* $U = 2 \times 0{,}014312944\ \mathrm{m/s^2} = \qty{0.028625887}{m/s^2}$.

*Làm tròn các độ bất định.* Tới hai chữ số, $u_\mathrm{c} = \qty{0.014}{m/s^2}$ và $U = \qty{0.029}{m/s^2}$.

*Làm tròn giá trị.* Chữ số cuối của $U$ ở vị trí thập phân thứ ba, nên $g = \qty{9.822}{m/s^2}$.

*Viết.* $g = (9{,}822 \pm 0{,}029)\ \mathrm{m/s^2}$ với $k = 2$ và $p \approx 95$ phần trăm. Theo cách viết gọn, nó là $g = 9{,}822(14)\ \mathrm{m/s^2}$.

*Kiểm tra.* Hai lần $u_\mathrm{c}$ đã làm tròn là 0,028, sai ở chữ số cuối. Hãy nhân trước, và chỉ làm tròn những gì bạn in ra.
:::

## Giữ các chữ số cho tới cuối

Việc làm tròn thuộc về kết quả được in ra và không thuộc về bước nào trước đó. Mỗi lần làm tròn sớm thêm một sai số mà bảng ngân sách không chứa. Đường thẳng của bài thực hành biên độ cho $T_0 = \qty{1.798621}{s}$ và $g = \qty{9.808345}{m/s^2}$ với $u_\mathrm{c} = \qty{0.019268}{m/s^2}$ (@sec:sys-amplitude-lab). Làm tròn $T_0$ thành 1,80 s trước khi tính $g$, và $g$ giảm $\qty{0.015024}{m/s^2}$, bằng 0,78 độ bất định chuẩn của nó. Làm tròn thành 1,799 s, và $g$ giảm $\qty{0.0041}{m/s^2}$, vẫn bằng một phần năm của $u_\mathrm{c}$. Máy tính giữ mười sáu chữ số mà không tốn gì. Hãy giữ tất cả chúng trong mọi bước trung gian, và chỉ làm tròn ở cuối.

## Cách viết gọn

CODATA 2022 cho hằng số hấp dẫn là $G = 6{,}674\,30(15) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ [@mohr2025]. Các chữ số trong ngoặc là độ bất định chuẩn theo đơn vị của các chữ số cuối của giá trị. Vậy ở đây $u = 0{,}000\,15 \times 10^{-11}$ cùng đơn vị. Đây là **cách viết gọn**, mà Chương 7 đã dùng cho các khối lượng của CODATA. Nó luôn mang một độ bất định chuẩn, không bao giờ là một độ bất định mở rộng. Độ bất định chuẩn tương đối là $u_\mathrm{r} = 0{,}000\,15/6{,}674\,30 = 2{,}2 \times 10^{-5}$. Kết quả của bài thực hành được viết $g = 9{,}822(14)\ \mathrm{m/s^2}$, nghĩa là $u_\mathrm{c} = \qty{0.014}{m/s^2}$.

Cách viết gọn tránh dấu $\pm$, nên người đọc không thể nhầm một độ bất định chuẩn với một độ bất định mở rộng. Nó cũng bớt được các số không lặp lại của một $u$ nhỏ. Đòi hỏi duy nhất của nó là giá trị kết thúc ở cùng vị trí thập phân với các chữ số trong ngoặc.

::: check chk:rpt-rounding
1. Một chiều dài ra kết quả $y = \qty{3.14159}{m}$ với $u = \qty{0.002718}{m}$. Hãy viết nó với $u$ làm tròn tới hai chữ số.
2. Hãy viết $G = 6{,}674\,255(92) \times 10^{-11}$, lấy từ bảng của `codata-g`, thành một giá trị và một độ bất định chuẩn, và tìm $u_\mathrm{r}$.
3. Mười số đọc biết độ lệch chuẩn của chính chúng rõ đến đâu?
:::
