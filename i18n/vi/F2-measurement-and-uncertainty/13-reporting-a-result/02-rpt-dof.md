---
title: Số bậc tự do và hệ số phủ
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/02-rpt-dof.md
source_hash: "b2806c53"
translator: agent
reviewed_by: ""
---

Hệ số $k = 1{,}960$ cho 95 phần trăm giả định rằng $u_\mathrm{c}$ được biết chính xác. Điều đó không bao giờ đúng. Một độ lệch chuẩn từ năm số đọc tự nó bất định khoảng một phần ba (@sec:rep-standard-deviation). Một đánh giá Loại B có thể chỉ đáng tin tới một phần tư (@sec:ins-type-b). Một khoảng dựng trên một $u_\mathrm{c}$ bất định phải rộng hơn để giữ xác suất của nó, và số bậc tự do cho biết rộng hơn bao nhiêu.

## Một đầu vào: hệ số t

Lấy giá trị trung bình $\bar{q}$ của $n$ số đọc với sai số Gauss. Theo @eq:dis-student-t, tỉ số $(\bar{q} - \mu)/s(\bar{q})$ tuân theo phân bố $t$ Student với $\nu = n - 1$ bậc tự do. Vậy khoảng $\bar{q} \pm t_p(\nu)\, s(\bar{q})$ chứa $\mu$ với xác suất $p$, trong đó $t_p(\nu)$ là hệ số $t$. Với 95 phần trăm, nó bằng 12,71 khi $\nu = 1$, 2,776 khi $\nu = 4$ và 2,042 khi $\nu = 30$. Nó giảm dần về 1,960 khi $\nu$ tăng (@fig:rpt-tfactor). @fig:rpt-coverage cho thấy độ rộng thêm đến từ đâu. Các đuôi của mật độ $t$ chứa nhiều xác suất hơn đuôi của phân bố Gauss, nên $\pm 2$ chứa 88,4 phần trăm khi $\nu = 4$, so với 95,45 phần trăm.

::: figure fig:rpt-coverage {fig=f2-13-coverage width=1 interactive=rpt-coverage}
Mật độ $t$ Student với bốn bậc tự do, một đường liền, và mật độ Gauss, một đường nét đứt, từ $-5$ đến 5. Diện tích dưới đường $t$ giữa $-2$ và 2 được tô và chứa 0,884 của xác suất. Phân bố Gauss chứa 0,954 giữa cùng các giới hạn đó. Đường $t$ thấp hơn ở giữa và cao hơn ở các đuôi. Trong hình trực tuyến, bạn đặt hệ số phủ $k$ và số bậc tự do $\nu$, và hai xác suất thay đổi theo.
:::

::: figure fig:rpt-tfactor {fig=f2-13-tfactor width=1}
Hệ số phủ $t_{95}(\nu)$ cho 95 phần trăm, theo số bậc tự do $\nu$ trên một trục logarit từ 2 đến 1000. Đường cong giảm từ 4,303 tại $\nu = 2$ và phẳng dần về 1,960, giá trị khi $\nu = \infty$, được ghi ở đầu bên phải. Một đường nét đứt đánh dấu $k = 2$, mà đường cong cắt qua giữa $\nu = 60$ và 61. Ba chấm đánh dấu các trường hợp của mục này. Giá trị trung bình của năm số đọc có 2,776 tại $\nu = 4$, cuốn sách của @ex:rpt-book có 2,447 tại $\nu = 6$, và cột mốc có 1,969 tại $\nu = 273$.
:::

## Nhiều đầu vào: công thức Welch-Satterthwaite

Một bảng ngân sách kết hợp nhiều số hạng, mỗi số hạng có số bậc tự do $\nu_i$ riêng. Viết $u_i(y) = \lvert c_i \rvert\, u(x_i)$ cho đóng góp của đầu vào $i$. GUM coi $(y - Y)/u_\mathrm{c}$ là một biến $t$ với **số bậc tự do hiệu dụng**
$$ \nu_\mathrm{eff} = \frac{u_\mathrm{c}^4(y)}{\displaystyle\sum_{i=1}^{N} \frac{u_i^4(y)}{\nu_i}} , $$ {#eq:rpt-welch}
công thức của Welch và Satterthwaite [@jcgm2008gum]. Một số hạng Loại A có $\nu_i = n - 1$, và một số hạng Loại B có $\nu_i$ của @sec:ins-type-b. Một giới hạn mà bạn coi là chính xác có $\nu_i = \infty$, và số hạng của nó rơi khỏi tổng. Khi đó $k_p = t_p(\nu_\mathrm{eff})$, với $\nu_\mathrm{eff}$ được hạ xuống số nguyên ngay dưới nó.

Công thức đúng trong những điều kiện nhất định. Các đầu vào phải độc lập, và đầu ra gần với phân bố chuẩn, như trong @sec:rpt-expanded. Công thức là một phép gần đúng khớp phương sai của $u_\mathrm{c}^2$, và nó không chính xác. Các đầu vào tương quan không có chỗ trong nó. Nếu hai đầu vào tương quan đều có $\nu_i = \infty$, như hai chiều dài của con lắc, hiệp phương sai của chúng ở lại trong $u_\mathrm{c}$ và không ở đâu khác. Hai điều suy ra từ dạng của @eq:rpt-welch. $\nu_\mathrm{eff}$ không bao giờ nhỏ hơn $\nu_i$ nhỏ nhất. Một số hạng có $\nu_i = \infty$ cộng vào $u_\mathrm{c}$ nhưng không vào tổng, nên nó làm tăng $\nu_\mathrm{eff}$.

::: example ex:rpt-book (Bề dày của một cuốn sách)
Một thước kẹp đọc bề dày của một cuốn sách năm lần: 24,31; 24,40; 24,33; 24,42 và 24,36 mm. Nhà sản xuất cho giới hạn sai số 0,02 mm. Hãy cho bề dày với một độ bất định mở rộng 95 phần trăm.

*Loại A.* Giá trị trung bình là 24,364 mm và $s = \qty{0.04615}{mm}$, nên $s/\sqrt{5} = \qty{0.020640}{mm}$ với $\nu = 4$.

*Loại B.* Giới hạn coi như một phân bố chữ nhật cho $0{,}02/\sqrt{3}\ \mathrm{mm} = \qty{0.011547}{mm}$. Giới hạn của nhà sản xuất được coi là chính xác, nên $\nu = \infty$.

*Kết hợp.* $u_\mathrm{c} = \sqrt{0{,}020640^2 + 0{,}011547^2}\ \mathrm{mm} = \qty{0.023650}{mm}$.

*Số bậc tự do.* Theo @eq:rpt-welch, $\nu_\mathrm{eff} = 0{,}023650^4/(0{,}020640^4/4) = 6{,}90$, hạ xuống 6.

*Mở rộng.* $t_{95}(6) = 2{,}447$, nên $U = 2{,}447 \times 0{,}023650\ \mathrm{mm} = \qty{0.0579}{mm}$. Bề dày là $(24{,}364 \pm 0{,}058)$ mm, với $k = 2{,}45$ và $p = 95$ phần trăm.

*Ý nghĩa.* Với $k = 2$, khoảng sẽ là $\pm 0{,}047$ mm, và nó sẽ chứa giá trị với xác suất 0,908 chứ không phải 0,954. Giới hạn của thước kẹp nâng $\nu_\mathrm{eff}$ từ 4 lên 6,9, vì nó cộng vào $u_\mathrm{c}$ mà không cộng gì vào tổng.
:::

## Số bậc tự do của cột mốc

@tbl:rpt-welch áp dụng @eq:rpt-welch cho con lắc của Chương 5. Các chiều dài, biên độ và đồng hồ dựa trên những giới hạn mà bảng ngân sách coi là chính xác. Ba số hạng có $\nu_i$ hữu hạn: độ tản mạn của năm lần chạy, và hai đánh giá của $r_\mathrm{g}^2$ và $C_\mathrm{b}$, mỗi đánh giá đáng tin tới khoảng 25 phần trăm.

| Đầu vào | $u_i(g)$ theo m/s² | $\nu_i$ | $u_i^4/\nu_i$ theo m⁴/s⁸ |
| --- | --- | --- | --- |
| $\ell$, $d$, $\theta_0$, đồng hồ | 0,006081; 0,015303; 0,001738; 0,000566 | $\infty$ | 0 |
| $T$, độ tản mạn của năm lần chạy | 0,001208 | 4 | $5{,}33 \times 10^{-13}$ |
| $r_\mathrm{g}^2$ | 0,007943 | 8 | $4{,}977 \times 10^{-10}$ |
| $C_\mathrm{b}$ | 0,002970 | 8 | $9{,}73 \times 10^{-12}$ |
| tổng | | | $5{,}080 \times 10^{-10}$ |

: Số bậc tự do hiệu dụng của bảng ngân sách con lắc của Chương 5. Độ bất định tổng hợp $u_\mathrm{c} = \qty{0.019301}{m/s^2}$ bao gồm hiệp phương sai của $\ell$ và $d$, vốn có $\nu = \infty$. {#tbl:rpt-welch}

Với $u_\mathrm{c}^4 = 1{,}3877 \times 10^{-7}\ \mathrm{m^4/s^8}$, công thức cho $\nu_\mathrm{eff} = 273{,}2$. Vậy $t_{95}(273) = 1{,}969$, và $k = 2$ chứa 95,35 phần trăm. Số hạng của $r_\mathrm{g}^2$ chiếm 98 phần trăm của tổng. Chính đánh giá bán kính quán tính, chứ không phải năm lần chạy, quyết định $u_\mathrm{c}$ được biết rõ đến đâu. Độ tản mạn của các lần chạy chỉ có bốn bậc tự do, nhưng số hạng của nó nhỏ, và lũy thừa bậc bốn còn làm nó nhỏ thêm.

Từ đó có một quy tắc kinh nghiệm. $k = 2$ chứa ít nhất 95 phần trăm khi $\nu_\mathrm{eff}$ bằng 61 trở lên. Dưới khoảng 30, hệ số $t$ có ảnh hưởng, và dưới 10 nó ảnh hưởng nhiều. Một bảng ngân sách lớn gồm các số hạng Loại B có nhiều bậc tự do. Một bảng ngân sách bị chi phối bởi vài số đọc lặp lại thì không.

::: check chk:rpt-dof
1. Mười số đọc cho $s(\bar{q}) = \qty{0.12}{s}$, và không đầu vào nào khác đáng kể. Tìm $U$ cho 95 phần trăm.
2. Một bảng ngân sách có $u_1 = 0{,}4$ với $\nu_1 = 4$ và $u_2 = 0{,}3$ với $\nu_2 = \infty$, cùng một đơn vị. Tìm $\nu_\mathrm{eff}$ và $k$ cho 95 phần trăm.
3. Vì sao thêm một đầu vào có $\nu = \infty$ lại làm tăng $\nu_\mathrm{eff}$, dù nó làm tăng độ bất định?
:::
