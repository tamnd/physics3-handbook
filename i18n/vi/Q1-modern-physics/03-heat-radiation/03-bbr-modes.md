---
title: Đếm lại các mode
source: content/Q1-modern-physics/03-heat-radiation/03-bbr-modes.md
source_hash: "5415e585"
translator: agent
reviewed_by: ""
---

Chương 1 kết thúc với một định luật khớp với bầu trời ở tần số thấp và sai rất xa ở tần số cao. Chương đó cho mỗi mode của hốc năng lượng trung bình $k_\mathrm{B}T$, và kết quả là định luật Rayleigh-Jeans (@sec:cri-cavity). Năm 1896 Wien đề xuất một định luật khác, khớp ở tần số cao. Vậy định luật nào đúng? Mùa thu năm 1900, các phép đo ở Berlin tại những bước sóng dài gấp mười lần mọi phép đo trước đó cho thấy mỗi định luật đúng ở đâu và sai ở đâu. Mục này đặt hai định luật cạnh các phép đo ấy của Heinrich Rubens và Ferdinand Kurlbaum.

## Định luật cổ điển trên một đơn vị bước sóng

Mật độ mode là $g(\nu) = 8\pi\nu^2/c^3$ (@eq:cri-mode-density). Với năng lượng trung bình $k_\mathrm{B}T$ cho mỗi mode, @eq:bbr-b-u cho độ chói của @eq:cri-rj-radiance, $B_\nu = 2\nu^2k_\mathrm{B}T/c^2$. Theo @eq:bbr-jacobian, với $\nu = c/\lambda$, cùng định luật đó trên một đơn vị bước sóng là

$$
B_\lambda = \frac{2ck_\mathrm{B}T}{\lambda^4}.
$$ {#eq:bbr-rj-lambda}

Ba tính chất của định luật này là những phép thử. Nó tăng theo $T$ ở mỗi bước sóng, nên bức xạ ở một bước sóng cố định là một đường thẳng theo $T$. Nó có dạng $T^5 f(\lambda T)$ của nhiệt động lực học Wien, với $f(x) = 2ck_\mathrm{B}/x^4$, nên nhiệt động lực học không loại bỏ nó. Và nó không có đỉnh: nó tăng không giới hạn khi $\lambda$ ngắn đi, và tích phân của nó trên mọi bước sóng là vô hạn. Các phổ thực có một đỉnh, @fig:bbr-planck-family, nên định luật này chỉ có thể đúng ở bước sóng dài, nếu nó đúng ở đâu đó.

## Định luật Wien năm 1896

Wien tìm một hàm $f$ có đỉnh và cho tổng hữu hạn. Mô hình của ông là một chất khí gồm các phân tử phát ra ánh sáng có bước sóng phụ thuộc vào tốc độ của chúng. Với phân bố tốc độ Maxwell, năm 1896 ông nhận được [@wien1896]

$$
B_\lambda = \frac{c_1}{\lambda^5}\,e^{-c_2/(\lambda T)},
$$ {#eq:bbr-wien-law}

với hai hằng số $c_1$ và $c_2$ cần làm khớp với các phép đo. Dạng của nó lại là $T^5 f(\lambda T)$. Hàm mũ làm $B_\lambda$ giảm về không ở bước sóng ngắn, nên tổng là hữu hạn, và nó tăng theo $T^4$. Đỉnh ở chỗ $\mathrm{d}B_\lambda/\mathrm{d}\lambda = 0$, tại $\lambda T = c_2/5$. Mô hình đằng sau định luật này yếu. Nhưng định luật khớp với các phép đo đầu tiên của Lummer và Pringsheim ở bước sóng vài micrômét. Vì thế năm 1899 phần lớn các nhà vật lí coi nó là định luật của bức xạ vật đen.

Ở bước sóng dài, nơi $c_2/(\lambda T)$ nhỏ, hàm mũ tiến về 1 và $B_\lambda \to c_1/\lambda^5$: định luật Wien ngừng tăng theo nhiệt độ. Định luật Rayleigh-Jeans tăng theo $T$ không giới hạn. Một phép đo ở một bước sóng dài và ở nhiều nhiệt độ có thể phân định giữa hai định luật.

## Tia dư

Vậy ta cần bước sóng dài. Năm 1900 các bước sóng dài nhất mà các nhà vật lí đo được ở gần $\qty{50}{\micro m}$. Để có chúng, Rubens dùng các tia dư của tinh thể. Tinh thể muối mỏ, natri clorua, trong suốt với ánh sáng nhìn thấy. Nhưng gần tần số mà các ion của nó dao động, nó phản xạ phần lớn ánh sáng chiếu lên nó, như kim loại. Cho ánh sáng từ một hốc nóng phản xạ bốn lần trên các tấm muối mỏ, @fig:bbr-reststrahlen. Khi đó gần hết các bước sóng bị mất, trừ những bước sóng gần dải phản xạ mạnh. Phần còn lại, các tia dư, là một dải gần $\qty{51.2}{\micro m}$. Fluorit, canxi florua, cho các dải gần $\qty{24.0}{\micro m}$ và $\qty{31.6}{\micro m}$.

::: figure fig:bbr-reststrahlen {fig=q1-03-reststrahlen width=1}
Các tia dư của muối mỏ, một sơ đồ không đúng tỉ lệ. Ánh sáng từ một vật đen ở nhiệt độ $T$ được phản xạ bởi bốn tấm muối mỏ. Mỗi tấm chỉ phản xạ tốt gần $\qty{51.2}{\micro m}$, nên sau bốn lần phản xạ gần như chỉ dải đó đến được pin nhiệt điện.
:::

::: experiment xp:bbr-rubens-kurlbaum (Các tia dư của một vật đen, 1900)
Heinrich Rubens và Ferdinand Kurlbaum làm việc tại Reichsanstalt ở Berlin. Họ đo các tia dư từ một vật đen ở các nhiệt độ từ $\qty{85}{K}$ đến $\qty{1773}{K}$ [@rubens1901]. Vật lạnh nhất được làm lạnh bằng không khí lỏng, còn vật nóng nhất là một hốc đốt nóng bằng điện. Một pin nhiệt điện ở $\qty{20}{°C}$ nhận các tia. Pin nhiệt điện cũng phát bức xạ về phía vật đen. Vì vậy số đọc tỉ lệ với hiệu $B_\lambda(T) - B_\lambda(\qty{293}{K})$. Số đọc bằng không khi vật đen ở nhiệt độ của pin nhiệt điện, và âm khi vật đen lạnh hơn. Các tác giả cho số đọc theo một thang mà trên đó số đọc ở $\qty{1273}{K}$ là 132. Họ báo cáo kết quả với Viện Hàn lâm Berlin ngày 25 tháng 10 năm 1900. Cuốn sách dùng các Bảng I và II của họ trong `data/Q1/rubens-kurlbaum1901/`.
:::

Ở một bước sóng, một định luật có dạng $B_\lambda(T)$ tiên đoán số đọc

$$
E(T) = 132 \times \frac{B_\lambda(T) - B_\lambda(\qty{293}{K})}{B_\lambda(\qty{1273}{K}) - B_\lambda(\qty{293}{K})}
$$ {#eq:bbr-isochromat}

theo thang của bài báo. Không có hằng số tự do nào. Các hằng số $c_1$, $c_2$ và $k_\mathrm{B}$ bị triệt tiêu, trừ $c_2$ nằm trong hàm mũ của Wien. Với Rayleigh-Jeans, $E = 132\,(T - \qty{293}{K})/\qty{980}{K}$, một đường thẳng trong @fig:bbr-isochromat. Với Wien, đặt $\theta = c_2/\lambda$, $E$ là cùng tỉ số đó của các số hạng $e^{-\theta/T}$. Với giá trị ngày nay $c_2 = hc/k_\mathrm{B} = \qty{1.4388e-2}{m K}$ và $\lambda = \qty{51.2}{\micro m}$, $\theta = \qty{281.0}{K}$.

::: figure fig:bbr-isochromat {fig=q1-03-isochromat width=0.8}
Các tia dư của muối mỏ ở $\qty{51.2}{\micro m}$: số đọc $E$ theo thang của Rubens và Kurlbaum theo nhiệt độ của vật đen (các chấm) [@rubens1901], định luật Rayleigh-Jeans (đường liền) và định luật Wien (nét đứt), cả hai từ @eq:bbr-isochromat. Cả hai định luật đi qua 0 ở $\qty{293}{K}$ và 132 ở $\qty{1273}{K}$ do cách chọn thang.
:::

| $T$ (K) | Đo được | Rayleigh-Jeans | Wien |
| --- | --- | --- | --- |
| 85 | $-20{,}6$ | $-28{,}0$ | $-109{,}3$ |
| 193 | $-11{,}8$ | $-13{,}5$ | $-47{,}3$ |
| 293 | 0 | 0 | 0 |
| 523 | 31,0 | 31,0 | 63,4 |
| 773 | 64,5 | 64,7 | 98,4 |
| 1023 | 98,1 | 98,3 | 118,7 |
| 1273 | 132 | 132 | 132 |
| 1523 | 164,5 | 165,7 | 141,3 |
| 1773 | 196,8 | 199,3 | 148,2 |

: Các tia dư của muối mỏ: các số đọc trong Bảng II của Rubens và Kurlbaum [@rubens1901]. Hai định luật ở trên cùng thang, tính với $c_2$ ngày nay. {#tbl:bbr-rubens}

@tbl:bbr-rubens và @fig:bbr-isochromat đưa ra kết luận. Trên nhiệt độ phòng, các số đọc nằm trên một đường thẳng, cách định luật Rayleigh-Jeans không quá 1,3 phần trăm ở mọi điểm. Định luật Wien gấp đôi số đọc ở $\qty{523}{K}$ và thấp hơn số đọc một phần tư ở $\qty{1773}{K}$. Thật ra định luật Wien không thể đạt tới số đọc ở $\qty{1773}{K}$ ở bất kì nhiệt độ nào. Khi $T$ tăng không giới hạn, hàm mũ tiến về 1 và @eq:bbr-isochromat tiến về 194,5, thấp hơn giá trị đo được 196,8. Vậy định luật Wien sai ở bước sóng này.

Định luật Rayleigh-Jeans cũng không khớp ở mọi nơi. Ở $\qty{85}{K}$ nó tiên đoán $-28{,}0$, còn phép đo là $-20{,}6$. Vật lạnh phát ra ít hơn mức mà $k_\mathrm{B}T$ cho mỗi mode cho, nhưng nhiều hơn nhiều so với mức định luật Wien cho.

## Mỗi định luật đúng ở đâu

Hai định luật tốt ở những vùng khác nhau, và biến số phân chia các vùng là $\lambda T$, hay số $x = c_2/(\lambda T)$. Với các tia dư của muối mỏ, $x = 0{,}16$ ở $\qty{1773}{K}$, nơi Rayleigh-Jeans khớp, và $x = 3{,}3$ ở $\qty{85}{K}$, nơi nó sai 36 phần trăm. Định luật Wien khớp ở nơi $x$ lớn, ở bước sóng ngắn và nhiệt độ thấp, nơi Lummer và Pringsheim đã kiểm tra nó lần đầu. Một định luật đúng phải trở thành định luật Rayleigh-Jeans khi $x$ nhỏ và định luật Wien khi $x$ lớn.

Planck tìm được một định luật như vậy vào tháng 10 năm 1900, vài ngày sau khi Rubens kể cho ông về các kết quả này. Cột cuối của Bảng II trong bài báo mang tên ông. Nó khớp với cả chín số đọc trong phạm vi 3,2 trên thang của bài báo. Bài báo cũng có một cột cho định luật của Rayleigh, ở dạng tháng 6 năm 1900 với một thừa số mũ thêm vào [@rayleigh1900]. Đó không phải là định luật của @eq:bbr-rj-lambda, và các giá trị của nó khác với các giá trị của @tbl:bbr-rubens. Phần sau của chương rút ra định luật Planck. Nó là định luật Rayleigh-Jeans với sai lệch dưới 10 phần trăm khi $\lambda T$ lớn hơn khoảng $\qty{77000}{\micro m K}$. Nó là định luật Wien với sai lệch dưới 10 phần trăm khi $\lambda T$ nhỏ hơn khoảng $\qty{6200}{\micro m K}$. Mặt Trời ở đỉnh phổ có $\lambda T$ gần $\qty{2900}{\micro m K}$, nằm hẳn trong vùng của Wien. Bầu trời của Chương 1 ở $\qty{68}{GHz}$ có $\lambda T$ gần $\qty{12000}{\micro m K}$, ở giữa hai vùng.

::: example ex:bbr-rubens-check (Một số đọc so với hai định luật)
Ở $T = \qty{1773}{K}$ số đọc với muối mỏ là 196,8. Tính giá trị Rayleigh-Jeans trên cùng thang, và nói mỗi định luật sai bao nhiêu phần trăm, với giá trị Wien 148,2 của @tbl:bbr-rubens.

$E_\mathrm{RJ} = 132 \times (\qty{1773}{K} - \qty{293}{K})/\qty{980}{K} = 199{,}3$. Nó cao hơn số đọc $(199{,}3 - 196{,}8)/196{,}8 = 1{,}3$ phần trăm. Giá trị Wien thấp hơn số đọc $(196{,}8 - 148{,}2)/196{,}8 = 24{,}7$ phần trăm. Sai số của số đọc không có trong bài báo. Nhưng các số đọc từ $\qty{523}{K}$ đến $\qty{1773}{K}$ nằm cách một đường thẳng không quá 1, nên sai số khoảng 1 là một ước đoán hợp lí. Rayleigh-Jeans sai khoảng 2,5 lần sai số như vậy và Wien khoảng năm mươi lần.
:::

::: check chk:bbr-modes
1. Ở một bước sóng dài cố định, độ chói của một vật đen tăng theo $T$ thế nào theo Rayleigh-Jeans, và theo Wien?
2. Vì sao Rubens và Kurlbaum nhận được các số đọc âm khi vật đen lạnh hơn $\qty{293}{K}$?
3. Với những giá trị nào của $x = c_2/(\lambda T)$ thì mỗi định luật khớp?
:::
