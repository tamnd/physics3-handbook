---
title: Đại lượng toàn phần là tổng
source: content/F3-mathematical-methods-for-physics-i/03-integrals/01-itg-sums.md
source_hash: "1f26da5f"
translator: agent
reviewed_by: ""
---

Một lực $F$ không đổi thực hiện công $W = Fd$ lên một vật dịch chuyển một quãng $d$ dọc theo nó. Khi lực thay đổi trong lúc vật chuyển động, công thức này không có nghĩa, vì không có một giá trị $F$ duy nhất để đặt vào. Lối ra là cắt chuyển động thành các bước nhỏ. Cho vật chuyển động dọc theo trục $x$ từ $x = a$ đến $x = b$, dưới tác dụng của một lực $F(x)$ dọc theo trục, phụ thuộc vào vị trí. Cắt khoảng đó thành $n$ bước có độ rộng $\Delta x = (b - a)/n$, và chọn một điểm $x_i$ trong bước $i$. Trong một bước, lực thay đổi ít, nên công của bước đó gần bằng $F(x_i)\,\Delta x$. Công toàn phần gần bằng tổng
$$ W \approx \sum_{i=1}^{n} F(x_i)\,\Delta x . $$ {#eq:itg-sum}
Mỗi số hạng là diện tích của một dải có độ rộng $\Delta x$ và chiều cao $F(x_i)$ dưới đồ thị của lực (@fig:itg-strips). Tổng là diện tích của tất cả các dải gộp lại.

::: figure fig:itg-strips {fig=f3-03-strips width=1 interactive=strip-sum}
Lực $F = kx$ của một lò xo với $k = \qty{200}{N/m}$, bị kéo giãn từ 0 đến \qty{0.10}{m}, và các dải của @eq:itg-sum với chiều cao lấy ở mép trái của mỗi dải: (a) 4 dải, (b) 8 dải, (c) 32 dải. Khe hở giữa các dải và đường thẳng co lại khi các dải hẹp hơn.
:::

## Lò xo

Lò xo là trường hợp mà vật lí phổ thông giải được mà không cần tích phân, nên nó là một phép thử tốt cho @eq:itg-sum.

::: example ex:itg-spring (Công để kéo giãn một lò xo)
Một lò xo có $k = \qty{200}{N/m}$. Tìm công để kéo giãn nó từ độ dài tự nhiên thêm \qty{0.10}{m}, với 4 dải, với 8 dải và với 32 dải. Lấy lực ở mép trái của mỗi dải, rồi ở mép phải.

*Ước lượng.* Lực tăng từ không đến $kx = (\qty{200}{N/m})(\qty{0.10}{m}) = \qty{20}{N}$. Giá trị trung bình của lực trên độ giãn phải vào khoảng một nửa của \qty{20}{N}, nên công vào khoảng $(\qty{10}{N})(\qty{0.10}{m}) = \qty{1.0}{J}$.

*Bốn dải.* Độ rộng là $\Delta x = \qty{0.025}{m}$, và các mép trái ở 0; 0,025; 0,050 và \qty{0.075}{m}. Các lực ở đó là 0; 5; 10 và \qty{15}{N}, nên
$$ W_\text{left} = (0 + 5 + 10 + 15)\ \mathrm{N} \times \qty{0.025}{m} = \qty{0.75}{J} . $$
Các mép phải ở 0,025; 0,050; 0,075 và \qty{0.100}{m}, với các lực 5; 10; 15 và \qty{20}{N}, và $W_\text{right} = (50\ \mathrm{N})(\qty{0.025}{m}) = \qty{1.25}{J}$.

*Nhiều dải hơn.* Cũng các tổng đó với 8 dải cho \qty{0.875}{J} và \qty{1.125}{J}, và với 32 dải cho \qty{0.96875}{J} và \qty{1.03125}{J}. Với $n$ dải, tổng trái bằng $kx^2/2$ nhân $1 - 1/n$, và tổng phải bằng $kx^2/2$ nhân $1 + 1/n$, vì các số nguyên từ 0 đến $n - 1$ có tổng là $n(n-1)/2$. Cả hai tiến tới $kx^2/2 = \qty{1.00}{J}$.

*Kiểm tra.* Lực tăng theo $x$, nên mép trái của mỗi dải cho quá ít và mép phải cho quá nhiều: công thực nằm giữa hai tổng với mọi $n$. Trung bình của hai tổng là \qty{1.00}{J} với mọi $n$, đúng bằng diện tích của tam giác dưới đường thẳng.
:::

Sai số của tổng trái là $kx^2/(2n)$: nó giảm tỉ lệ với $1/n$. Với 32 dải, sai số là \qty{0.031}{J}, tức 3 phần trăm. Một cách chọn điểm thứ ba cho kết quả tốt hơn nhiều. Lấy lực ở giữa mỗi dải: với 4 dải, các lực là 2,5; 7,5; 12,5 và \qty{17.5}{N}, và tổng là $(\qty{40}{N})(\qty{0.025}{m}) = \qty{1.00}{J}$, không có sai số nào. Dưới một đường thẳng, phần của dải nằm trên đường thẳng ở một bên điểm giữa có cùng diện tích với phần nằm dưới đường thẳng ở bên kia. Với một đường cong, điểm giữa không cho kết quả đúng tuyệt đối, nhưng nó tốt hơn cả hai mép, như @sec:itg-numerical chỉ ra.

## Tích phân

Cho số dải tăng không giới hạn. Với một lực thay đổi trơn, tổng của @eq:itg-sum tiến tới một con số, dù bạn chọn điểm $x_i$ nào trong mỗi dải. Giới hạn này là tích phân xác định của $F$ từ $a$ đến $b$:
$$ \int_a^b F(x)\,\mathrm{d}x = \lim_{n \to \infty} \sum_{i=1}^{n} F(x_i)\,\Delta x , \qquad W = \int_a^b F(x)\,\mathrm{d}x . $$ {#eq:itg-definition}
Dấu $\int$ là một chữ S dài, chỉ một tổng, và $\mathrm{d}x$ gợi lại độ rộng $\Delta x$ của các dải. Hàm $F$ là hàm dưới dấu tích phân, còn $a$ và $b$ là các cận. Chữ $x$ là một biến câm: $\int_a^b F(u)\,\mathrm{d}u$ là cùng một con số. Giới hạn tồn tại với mọi hàm liên tục, và với các hàm có hữu hạn bước nhảy; chứng minh có trong math3:N1, Chương 10.

Hãy đọc đơn vị từ tổng. Mỗi số hạng là một lực nhân một độ dài, nên tích phân của một lực tính bằng niutơn theo một độ dài tính bằng mét có đơn vị jun. Đơn vị của một tích phân là đơn vị của hàm dưới dấu tích phân nhân với đơn vị của biến. Tích phân của một tốc độ tính bằng m/s theo một thời gian tính bằng s là một quãng đường tính bằng mét. Tích phân của một khối lượng riêng tính bằng kg/m theo một độ dài là một khối lượng. @sec:itg-misconceptions quay lại quy tắc này.

Các dự đoán của @fig:itg-predict suy ra từ các diện tích. Cả ba lực đều kết thúc ở \qty{20}{N}, nên cả ba đường cong nằm dưới hình chữ nhật có chiều cao \qty{20}{N} và chiều rộng \qty{0.10}{m}, có diện tích \qty{2.0}{J}. Câu trả lời của học sinh là hình chữ nhật này, và nó chỉ đúng với một lực bằng \qty{20}{N} ngay từ đầu. Đường thẳng (B) cắt hình chữ nhật làm đôi: \qty{1.0}{J}. Đường cong (A) nằm trên đường thẳng, nên công của nó lớn hơn \qty{1.0}{J}, và đường cong (C) nằm dưới đường thẳng, nên công của nó nhỏ hơn. @exr:itg-predict-check cho các con số.

## Diện tích có dấu

Một dải mà $F(x_i) < 0$ thêm một số hạng âm vào tổng. Tích phân là diện tích phía trên trục trừ diện tích phía dưới trục, một diện tích có dấu. Trong vật lí, dấu có một ý nghĩa. Một lực ngược chiều chuyển động lấy năng lượng từ vật, và công của nó là âm.

::: figure fig:itg-signed-area {fig=f3-03-signed-area width=0.8}
Lực của một lò xo lên một khối, $F = -kx$, khi khối chuyển động từ $x = \qty{-0.05}{m}$ đến $x = \qty{0.10}{m}$. Bên trái vị trí tự nhiên, lò xo đẩy khối về phía trước, và diện tích được tính là dương. Bên phải vị trí đó, lò xo kéo ngược lại, và diện tích được tính là âm.
:::

Một khối trên mặt bàn nhẵn được gắn vào lò xo của @ex:itg-spring. Nó chuyển động từ $x = \qty{-0.05}{m}$, nơi lò xo bị nén, đến $x = \qty{0.10}{m}$, nơi lò xo bị giãn. Lực của lò xo lên khối là $F = -kx$ (@fig:itg-signed-area). Trên phần đầu của đường đi, lò xo đẩy khối về phía trước, và tam giác phía trên trục có diện tích $\tfrac12(\qty{0.05}{m})(\qty{10}{N}) = \qty{0.25}{J}$. Trên phần thứ hai, lò xo kéo ngược lại, và tam giác phía dưới trục có diện tích $\tfrac12(\qty{0.10}{m})(\qty{20}{N}) = \qty{1.00}{J}$. Công của lò xo là $\qty{0.25}{J} - \qty{1.00}{J} = \qty{-0.75}{J}$: khối mất \qty{0.75}{J} động năng, và lò xo tích trữ nó.

Hai quy tắc suy ra từ tổng. Tích phân trên hai khoảng liền nhau bằng tổng của hai tích phân, và tích phân từ $b$ ngược về $a$ bằng số đối của tích phân từ $a$ đến $b$, vì mọi $\Delta x$ đổi dấu:
$$ \int_a^b F\,\mathrm{d}x + \int_b^c F\,\mathrm{d}x = \int_a^c F\,\mathrm{d}x , \qquad \int_b^a F\,\mathrm{d}x = -\int_a^b F\,\mathrm{d}x . $$ {#eq:itg-rules}
Vậy lò xo thực hiện công \qty{-0.75}{J} trên đường đi ra và \qty{0.75}{J} trên đường quay về. Tổng trên cả vòng đi và về bằng không, như phải thế với một lò xo tích trữ năng lượng rồi trả lại. Dây chun của bài thực hành không trả lại toàn bộ.

## Diện tích tăng với tốc độ bằng chiều cao

Các tổng với nhiều dải thì chậm. Một ý tưởng thứ hai làm cho phần lớn các tích phân trở nên nhanh. Giữ điểm bắt đầu của độ giãn ở không, và cho điểm cuối $x$ thay đổi. Công đã thực hiện đến lúc đó là một hàm của $x$:
$$ W(x) = \int_0^x F(x')\,\mathrm{d}x' . $$
Biến câm bây giờ là $x'$, vì $x$ là cận. Dời điểm cuối từ $x$ đến $x + \mathrm{d}x$. Diện tích tăng thêm một dải mỏng, có chiều cao $F(x)$ và độ rộng $\mathrm{d}x$, nên $\mathrm{d}W = F(x)\,\mathrm{d}x$ và
$$ \frac{\mathrm{d}W}{\mathrm{d}x} = F(x) . $$ {#eq:itg-rate}
Diện tích dưới một đường cong tăng với tốc độ bằng chiều cao của đường cong (@fig:itg-area-function). Đây là định lí cơ bản của giải tích. Nó biến một tích phân thành việc tìm một hàm có đạo hàm bằng hàm dưới dấu tích phân. Một hàm $G$ như vậy, với $G' = f$, là một nguyên hàm của $f$. Hai nguyên hàm sai khác nhau một hằng số, hằng số này triệt tiêu trong một hiệu, nên
$$ \int_a^b f(x)\,\mathrm{d}x = G(b) - G(a) = \Bigl[ G(x) \Bigr]_a^b , \qquad G'(x) = f(x) . $$ {#eq:itg-ftc}
Chứng minh có trong math3:N1, Chương 11.

::: figure fig:itg-area-function {fig=f3-03-area-function width=1}
(a) Lực $F = kx$ của lò xo, và diện tích $W(x)$ từ 0 đến $x$. Thêm một dải có độ rộng $\mathrm{d}x$ cộng $F(x)\,\mathrm{d}x$ vào diện tích. (b) Diện tích $W(x) = kx^2/2$ như một hàm của điểm cuối. Hệ số góc của nó tại mỗi $x$ là chiều cao $F(x)$ của đường cong trong (a).
:::

Với lò xo, $F = kx$, và hàm $kx^2/2$ có đạo hàm $kx$. Vậy
$$ W = \int_0^x kx'\,\mathrm{d}x' = \Bigl[ \tfrac12 kx'^2 \Bigr]_0^x = \tfrac12 kx^2 , $$ {#eq:itg-spring-work}
bằng \qty{1.00}{J} với lò xo của @ex:itg-spring, đúng là giới hạn của các tổng. Định lí này cũng cho một cách kiểm tra mọi tích phân trong chương này. Lấy đạo hàm câu trả lời của bạn theo cận trên: bạn phải nhận lại hàm dưới dấu tích phân.

Cùng quy tắc đó nối các cặp đại lượng khác. Vị trí là tích phân của vận tốc theo thời gian, điện tích đi qua một điểm của dây dẫn là tích phân của dòng điện, và năng lượng mà một bóng đèn tiêu thụ là tích phân của công suất của nó. Trong mỗi cặp, tốc độ biến đổi là đạo hàm của đại lượng toàn phần. Một ô tô xuất phát từ trạng thái nghỉ với tốc độ $v = ct$ đi được $\int_0^t ct'\,\mathrm{d}t' = \tfrac12 ct^2$ trong thời gian $t$, đúng công thức của vật lí phổ thông cho một gia tốc không đổi $c$.

## Giá trị trung bình của một hàm

Chia một tích phân cho độ rộng của khoảng lấy tích phân, bạn có giá trị trung bình của hàm trên khoảng đó:
$$ \bar{f} = \frac{1}{b - a} \int_a^b f(x)\,\mathrm{d}x . $$ {#eq:itg-mean}
Trên hình vẽ, $\bar{f}$ là chiều cao của hình chữ nhật có cùng đáy và cùng diện tích với miền dưới đường cong. Lực trung bình của lò xo trên độ giãn là $\qty{1.00}{J}/\qty{0.10}{m} = \qty{10}{N}$, một nửa lực cuối, như ước lượng của @ex:itg-spring đã giả định. Giá trị trung bình của $\sin^2$ trên một chu kì trọn vẹn là $\tfrac12$, và Chương 13 dùng điều này cho công suất trung bình của một dao động.

::: check chk:itg-sums
1. Một ô tô xuất phát từ trạng thái nghỉ với tốc độ $v = (\qty{2.0}{m/s^2})\,t$. Ước lượng quãng đường nó đi được trong \qty{5.0}{s} đầu tiên với 5 dải \qty{1.0}{s} và tốc độ ở mép trái của mỗi dải. Sau đó tìm quãng đường chính xác.
2. Tìm $\int_0^\pi \sin x\,\mathrm{d}x$ và $\int_0^{2\pi} \sin x\,\mathrm{d}x$. Vì sao tích phân thứ hai bằng không?
3. Một lực $F = 3{,}0 + 4{,}0x^2$, tính bằng niutơn với $x$ tính bằng mét, đẩy một vật từ $x = 0$ đến $x = \qty{1.5}{m}$. Tìm công, và lực trung bình trên đường đi.
:::
