---
title: Đại lượng toàn phần là tổng
source: content/F3-mathematical-methods-for-physics-i/03-integrals/01-itg-sums.md
source_hash: "a54eb608"
translator: agent
reviewed_by: ""
---

Kéo từ từ một lò xo, bạn cảm thấy lực tăng lên theo từng xentimét. Một lực $F$ không đổi thực hiện công $W = Fd$ lên một vật dịch chuyển một quãng $d$ theo hướng của lực. Với lò xo, công thức này không có nghĩa, vì không có một giá trị $F$ duy nhất để đặt vào. Cách giải quyết là cắt chuyển động thành các bước nhỏ. Cho một vật chuyển động dọc theo trục $x$ từ $x = a$ đến $x = b$, dưới tác dụng của một lực $F(x)$ dọc theo trục. Cắt khoảng đó thành $n$ bước có độ rộng $\Delta x = (b - a)/n$, và chọn một điểm $x_i$ trong bước $i$. Trong một bước, lực thay đổi ít, nên công của bước đó gần bằng $F(x_i)\,\Delta x$. Công toàn phần gần bằng tổng
$$ W \approx \sum_{i=1}^{n} F(x_i)\,\Delta x . $$ {#eq:itg-sum}
Mỗi số hạng là diện tích của một dải có độ rộng $\Delta x$ và chiều cao $F(x_i)$ dưới đồ thị của lực (@fig:itg-strips). Tổng là diện tích của tất cả các dải gộp lại.

::: figure fig:itg-strips {fig=f3-03-strips width=1 interactive=strip-sum}
Lực $F = kx$ của một lò xo với $k = \qty{200}{N/m}$, bị kéo giãn từ 0 đến \qty{0.10}{m}, và các dải của @eq:itg-sum có chiều cao lấy ở mép trái: (a) 4 dải, (b) 8 dải, (c) 32 dải. Các dải càng hẹp thì khe hở giữa chúng và đường thẳng càng nhỏ.
:::

## Lò xo

Với lò xo, vật lí phổ thông tìm được công mà không cần tích phân, nên đây là một phép thử tốt cho @eq:itg-sum.

::: example ex:itg-spring (Công để kéo giãn một lò xo)
Một lò xo có $k = \qty{200}{N/m}$. Tìm công để kéo giãn nó từ độ dài tự nhiên thêm \qty{0.10}{m}, với 4 dải, với 8 dải và với 32 dải. Lấy lực ở mép trái của mỗi dải, rồi ở mép phải.

*Ước lượng.* Lực tăng từ không đến $kx = (\qty{200}{N/m})(\qty{0.10}{m}) = \qty{20}{N}$. Lực trung bình trong cả quá trình giãn phải vào khoảng một nửa của \qty{20}{N}, nên công vào khoảng $(\qty{10}{N})(\qty{0.10}{m}) = \qty{1.0}{J}$.

*Bốn dải.* Độ rộng là $\Delta x = \qty{0.025}{m}$, và các mép trái ở 0; 0,025; 0,050 và \qty{0.075}{m}. Các lực ở đó là 0; 5; 10 và \qty{15}{N}, nên
$$ W_\text{trái} = (0 + 5 + 10 + 15)\ \mathrm{N} \times \qty{0.025}{m} = \qty{0.75}{J} . $$
Các mép phải ở 0,025; 0,050; 0,075 và \qty{0.100}{m}, với các lực 5; 10; 15 và \qty{20}{N}, và $W_\text{phải} = (50\ \mathrm{N})(\qty{0.025}{m}) = \qty{1.25}{J}$.

*Nhiều dải hơn.* Tính như vậy với 8 dải, ta được \qty{0.875}{J} và \qty{1.125}{J}, và với 32 dải là \qty{0.96875}{J} và \qty{1.03125}{J}. Các số nguyên từ 0 đến $n - 1$ có tổng là $n(n-1)/2$. Vì vậy với $n$ dải, tổng trái bằng $kx^2/2$ nhân $1 - 1/n$, và tổng phải bằng $kx^2/2$ nhân $1 + 1/n$. Cả hai tiến tới $kx^2/2 = \qty{1.00}{J}$.

*Kiểm tra.* Lực tăng theo $x$, nên lấy mép trái của mỗi dải thì thiếu, lấy mép phải thì thừa. Với mọi $n$, công thực sự nằm giữa hai tổng. Trung bình của hai tổng là \qty{1.00}{J} với mọi $n$, đúng bằng diện tích của tam giác dưới đường thẳng.
:::

Sai số của tổng trái là $kx^2/(2n)$: nó giảm tỉ lệ với $1/n$. Với 32 dải, sai số là \qty{0.031}{J}, tức 3 phần trăm. Còn một cách chọn điểm thứ ba tốt hơn nhiều. Lấy lực ở giữa mỗi dải. Với 4 dải, các lực là 2,5; 7,5; 12,5 và \qty{17.5}{N}, và tổng là $(\qty{40}{N})(\qty{0.025}{m}) = \qty{1.00}{J}$, không có sai số nào. Lí do thấy ngay trên hình. Ở một bên điểm giữa, một góc của dải nhô lên trên đường thẳng, còn ở bên kia lại thiếu một góc bằng đúng như thế. Với một đường cong, điểm giữa không cho kết quả chính xác, nhưng vẫn tốt hơn cả hai mép, như bạn sẽ thấy ở @sec:itg-numerical.

## Tích phân

Cho số dải tăng không giới hạn. Với một lực thay đổi trơn, tổng của @eq:itg-sum tiến tới một con số, dù bạn chọn điểm $x_i$ nào trong mỗi dải. Giới hạn này là tích phân xác định của $F$ từ $a$ đến $b$:
$$ \int_a^b F(x)\,\mathrm{d}x = \lim_{n \to \infty} \sum_{i=1}^{n} F(x_i)\,\Delta x , \qquad W = \int_a^b F(x)\,\mathrm{d}x . $$ {#eq:itg-definition}
Dấu $\int$ là một chữ S dài, chỉ một tổng, và $\mathrm{d}x$ gợi lại độ rộng $\Delta x$ của các dải. Hàm $F$ là hàm dưới dấu tích phân, còn $a$ và $b$ là các cận. Chữ $x$ là một biến câm: $\int_a^b F(u)\,\mathrm{d}u$ là cùng một con số. Giới hạn tồn tại với mọi hàm liên tục, và với các hàm có hữu hạn bước nhảy; chứng minh có trong math3:N1, Chương 10.

Đơn vị của tích phân đọc được ngay từ tổng. Mỗi số hạng là một lực tính bằng niutơn nhân với một độ dài tính bằng mét, nên tích phân tính bằng jun. Nói chung, đơn vị của một tích phân là đơn vị của hàm dưới dấu tích phân nhân với đơn vị của biến. Lấy tích phân của tốc độ (m/s) theo thời gian (s), ta được quãng đường tính bằng mét. Lấy tích phân của mật độ (kg/m) theo độ dài (m), ta được khối lượng tính bằng kilôgam. @sec:itg-misconceptions sẽ quay lại quy tắc này.

Bây giờ bạn có thể kiểm tra dự đoán của mình cho @fig:itg-predict bằng các diện tích. Cả ba lực đều kết thúc ở \qty{20}{N}, nên cả ba đường cong nằm gọn trong hình chữ nhật cao \qty{20}{N} và rộng \qty{0.10}{m}. Diện tích của hình chữ nhật này là \qty{2.0}{J}. Đó là câu trả lời của học sinh, và nó chỉ đúng với một lực bằng \qty{20}{N} ngay từ đầu. Đường thẳng (B) cắt hình chữ nhật làm đôi: \qty{1.0}{J}. Đường cong (A) nằm trên đường thẳng, nên công lớn hơn \qty{1.0}{J}, và đường cong (C) nằm dưới đường thẳng, nên công nhỏ hơn. Các con số có trong @exr:itg-predict-check.

## Diện tích có dấu

Dải nào có $F(x_i) < 0$ thì đóng góp một số hạng âm vào tổng. Vì vậy tích phân bằng diện tích phía trên trục trừ diện tích phía dưới trục, một diện tích có dấu. Trong vật lí, dấu này có ý nghĩa. Một lực ngược chiều chuyển động lấy bớt năng lượng của vật, và công của lực đó là âm.

::: figure fig:itg-signed-area {fig=f3-03-signed-area width=0.8}
Lực của một lò xo lên một khối, $F = -kx$, khi khối chuyển động từ $x = \qty{-0.05}{m}$ đến $x = \qty{0.10}{m}$. Bên trái vị trí tự nhiên, lò xo đẩy khối về phía trước, và diện tích được tính là dương. Bên phải vị trí đó, lò xo kéo ngược lại, và diện tích được tính là âm.
:::

Một khối trên mặt bàn nhẵn được gắn vào lò xo của @ex:itg-spring. Nó chuyển động từ $x = \qty{-0.05}{m}$, nơi lò xo bị nén, đến $x = \qty{0.10}{m}$, nơi lò xo bị giãn. Lực của lò xo lên khối là $F = -kx$ (@fig:itg-signed-area). Trên phần đầu của đường đi, lò xo đẩy khối về phía trước, và tam giác phía trên trục có diện tích $\tfrac12(\qty{0.05}{m})(\qty{10}{N}) = \qty{0.25}{J}$. Trên phần thứ hai, lò xo kéo ngược lại, và tam giác phía dưới trục có diện tích $\tfrac12(\qty{0.10}{m})(\qty{20}{N}) = \qty{1.00}{J}$. Công của lò xo là $\qty{0.25}{J} - \qty{1.00}{J} = \qty{-0.75}{J}$: khối mất \qty{0.75}{J} động năng, và lò xo tích trữ nó.

Từ tổng suy ra hai quy tắc. Tích phân trên hai khoảng liền nhau bằng tổng của hai tích phân. Còn tích phân từ $b$ ngược về $a$ thì bằng số đối của tích phân từ $a$ đến $b$, vì mọi $\Delta x$ đều đổi dấu:
$$ \int_a^b F\,\mathrm{d}x + \int_b^c F\,\mathrm{d}x = \int_a^c F\,\mathrm{d}x , \qquad \int_b^a F\,\mathrm{d}x = -\int_a^b F\,\mathrm{d}x . $$ {#eq:itg-rules}
Vậy lò xo thực hiện công \qty{-0.75}{J} trên đường đi ra và \qty{0.75}{J} trên đường quay về. Tổng cho cả lượt đi và về bằng không, vì lò xo tích trữ năng lượng rồi trả lại hết. Dây chun của bài thực hành không trả lại toàn bộ.

## Diện tích tăng với tốc độ bằng chiều cao

Cộng nhiều dải thì lâu. Với nhiều tích phân, có một cách nhanh hơn hẳn. Giữ điểm bắt đầu của độ giãn ở không, và cho điểm cuối $x$ thay đổi. Công đã thực hiện đến lúc đó là một hàm của $x$:
$$ W(x) = \int_0^x F(x')\,\mathrm{d}x' . $$
Biến câm bây giờ là $x'$, vì $x$ là cận. Dời điểm cuối từ $x$ đến $x + \mathrm{d}x$. Diện tích tăng thêm một dải mỏng, có chiều cao $F(x)$ và độ rộng $\mathrm{d}x$, nên $\mathrm{d}W = F(x)\,\mathrm{d}x$ và
$$ \frac{\mathrm{d}W}{\mathrm{d}x} = F(x) . $$ {#eq:itg-rate}
Diện tích dưới một đường cong tăng với tốc độ bằng chiều cao của đường cong (@fig:itg-area-function). Đây là định lí cơ bản của giải tích. Nó biến một tích phân thành việc tìm một hàm có đạo hàm bằng hàm dưới dấu tích phân. Một hàm $G$ như vậy, với $G' = f$, là một nguyên hàm của $f$. Hai nguyên hàm của cùng một hàm chỉ khác nhau một hằng số, và hằng số này triệt tiêu khi lấy hiệu, nên
$$ \int_a^b f(x)\,\mathrm{d}x = G(b) - G(a) = \Bigl[ G(x) \Bigr]_a^b , \qquad G'(x) = f(x) . $$ {#eq:itg-ftc}
Chứng minh có trong math3:N1, Chương 11.

::: figure fig:itg-area-function {fig=f3-03-area-function width=1}
(a) Lực $F = kx$ của lò xo, và diện tích $W(x)$ từ 0 đến $x$. Thêm một dải có độ rộng $\mathrm{d}x$ cộng $F(x)\,\mathrm{d}x$ vào diện tích. (b) Diện tích $W(x) = kx^2/2$ như một hàm của điểm cuối. Hệ số góc của nó tại mỗi $x$ là chiều cao $F(x)$ của đường cong trong (a).
:::

Với lò xo, $F = kx$, và hàm $kx^2/2$ có đạo hàm $kx$. Vậy
$$ W = \int_0^x kx'\,\mathrm{d}x' = \Bigl[ \tfrac12 kx'^2 \Bigr]_0^x = \tfrac12 kx^2 , $$ {#eq:itg-spring-work}
bằng \qty{1.00}{J} với lò xo của @ex:itg-spring, đúng là giới hạn của các tổng. Nhờ định lí này, bạn kiểm tra được mọi tích phân trong chương. Lấy đạo hàm của kết quả theo cận trên: bạn phải gặp lại hàm dưới dấu tích phân.

Quy tắc này cũng nối các cặp đại lượng khác. Lấy tích phân của vận tốc (m/s) theo thời gian (s), ta được độ dịch chuyển tính bằng mét. Tích phân của dòng điện tính bằng ampe là điện tích, tính bằng culông, đi qua một điểm của dây dẫn. Tích phân của công suất bóng đèn tính bằng oát là năng lượng mà đèn tiêu thụ, tính bằng jun. Trong mỗi cặp, tốc độ biến đổi là đạo hàm của đại lượng toàn phần. Một ô tô xuất phát từ trạng thái nghỉ với tốc độ $v = ct$ đi được $\int_0^t ct'\,\mathrm{d}t' = \tfrac12 ct^2$ trong thời gian $t$, đúng là công thức của vật lí phổ thông cho chuyển động có gia tốc không đổi $c$.

## Giá trị trung bình của một hàm

Một ô tô đi \qty{100}{km} trong \qty{2}{h}: tốc độ trung bình là quãng đường, vốn là một tích phân, chia cho thời gian. Cũng vậy, chia một tích phân bất kì cho độ rộng của khoảng lấy tích phân, bạn có giá trị trung bình của hàm trên khoảng đó:
$$ \bar{f} = \frac{1}{b - a} \int_a^b f(x)\,\mathrm{d}x . $$ {#eq:itg-mean}
Trên hình vẽ, $\bar{f}$ là chiều cao của hình chữ nhật có cùng đáy và cùng diện tích với miền dưới đường cong. Lực trung bình của lò xo trên độ giãn là $\qty{1.00}{J}/\qty{0.10}{m} = \qty{10}{N}$, một nửa lực cuối, đúng như ước lượng ở @ex:itg-spring. Giá trị trung bình có cùng đơn vị với chính hàm số, ở đây là niutơn. Giá trị trung bình của $\sin^2$ trên một chu kì trọn vẹn là $\tfrac12$, và Chương 13 dùng điều này cho công suất trung bình của một dao động.

::: check chk:itg-sums
1. Một ô tô xuất phát từ trạng thái nghỉ với tốc độ $v = (\qty{2.0}{m/s^2})\,t$. Ước lượng quãng đường nó đi được trong \qty{5.0}{s} đầu tiên với 5 dải \qty{1.0}{s} và tốc độ ở mép trái của mỗi dải. Sau đó tìm quãng đường chính xác.
2. Tìm $\int_0^\pi \sin x\,\mathrm{d}x$ và $\int_0^{2\pi} \sin x\,\mathrm{d}x$. Vì sao tích phân thứ hai bằng không?
3. Một lực $F = 3{,}0 + 4{,}0x^2$, tính bằng niutơn với $x$ tính bằng mét, đẩy một vật từ $x = 0$ đến $x = \qty{1.5}{m}$. Tìm công, và lực trung bình trên đường đi.
:::
