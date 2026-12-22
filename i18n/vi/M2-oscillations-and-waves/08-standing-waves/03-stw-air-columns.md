---
title: Cột không khí
source: content/M2-oscillations-and-waves/08-standing-waves/03-stw-air-columns.md
source_hash: "43451834"
translator: agent:e1ch03
reviewed_by: ""
---

Thổi ngang qua miệng một [ống nghiệm]{.idx}, hay thổi vào một cây [sáo]{.idx}, và không khí bên trong ống sẽ phát ra âm. Không khí trong một ống có các mode, giống như một sợi dây, và chiều dài của ống quyết định tần số của chúng. Trong mục này, ta xét cái ống theo cách đã xét sợi dây. Tập M6 (Âm học) suy ra phương trình sóng của âm thanh và nghiên cứu đầy đủ các nhạc cụ thật; ở đây ta dùng tốc độ âm đo được và các điều kiện ở hai đầu ống.

## Âm thanh trong một ống {#sec:stw-sound}

Âm thanh trong không khí là một sóng dọc. Các lớp không khí chuyển động qua lại dọc theo phương truyền sóng, giống như các vòng của lò xo slinky ở Chương 6. Gọi $\xi(x, t)$ là độ dịch chuyển của lớp không khí có vị trí cân bằng tại $x$. Trong một ống hẹp, $\xi$ tuân theo cùng phương trình sóng như một sợi dây, với tốc độ âm thay cho $\sqrt{F_\mathrm{T}/\mu}$. Ở chỗ hai lớp kề nhau chuyển động lại gần nhau, không khí bị nén và áp suất của nó tăng lên. Ở chỗ chúng chuyển động ra xa nhau, áp suất giảm xuống. Vì vậy độ biến thiên áp suất lớn nhất ở chỗ $\xi$ thay đổi nhanh nhất dọc theo ống, và bằng không ở chỗ $\xi$ lớn nhất. Trong một sóng dừng, một nút của độ dịch chuyển là một bụng của áp suất, và một bụng của độ dịch chuyển là một nút của áp suất.

[Tốc độ âm trong không khí]{.idx key="tốc độ âm!trong không khí"} là một con số đo được, và nó phụ thuộc vào nhiệt độ. Trong không khí khô ở áp suất mực nước biển, nó bằng \qty{331.5}{m/s} ở \qty{0}{°C} và \qty{343.4}{m/s} ở \qty{20}{°C}, và tăng thêm khoảng \qty{0.6}{m/s} cho mỗi kelvin [@cramer1993]. Không khí ẩm truyền âm nhanh hơn một chút. Ở \qty{20}{°C} và [độ ẩm]{.idx key="tốc độ âm!và độ ẩm"} 50 phần trăm, nó cộng thêm khoảng \qty{0.6}{m/s}, chưa tới một phần trăm. Bộ dữ liệu `speed-of-sound-air` liệt kê tốc độ âm từ \qty{0}{°C} đến \qty{30}{°C}, cho không khí khô, không khí bão hòa một nửa và không khí bão hòa. Trong chương này ta lấy $v = \qty{343}{m/s}$, tốc độ trong không khí khô ở \qty{20}{°C}, trừ khi bài toán cho một nhiệt độ khác.

## Đầu hở và đầu kín {#sec:stw-tube-ends}

Ở một [đầu kín]{.idx key="ống!đầu kín"}, không khí không thể chuyển động, nên đầu kín là một nút của độ dịch chuyển, giống như đầu cố định của một sợi dây. Ở một [đầu hở]{.idx key="ống!đầu hở"}, không khí trong ống gặp căn phòng rộng mở, nơi giữ áp suất bằng áp suất của phòng. Vậy một đầu hở là một nút của áp suất, tức là một bụng của độ dịch chuyển. @fig:stw-tube-modes vẽ các mode đầu tiên của hai loại ống.

::: figure fig:stw-tube-modes {fig=m2-08-tube-modes width=1 interactive=stw-tube-modes}
Ba mode đầu tiên của (a) một ống hở hai đầu và (b) một ống kín ở đầu bên trái và hở ở đầu bên phải. Trong mỗi mode, đường cong màu mực là độ dịch chuyển lớn nhất của không khí dọc theo ống, còn đường cong màu nhấn là độ biến thiên áp suất lớn nhất. Các chấm biểu diễn các lớp không khí ở thời điểm độ dịch chuyển lớn nhất. Hãy tìm các nút của độ dịch chuyển trong mỗi ống, và so sánh số phần tư bước sóng vừa khít trong ống.
:::

Một ống hở hai đầu có một bụng của độ dịch chuyển ở mỗi đầu. Giữa hai bụng có một số nguyên nửa bước sóng, như giữa hai nút của một sợi dây. Vậy ống hở có cùng các tần số như một sợi dây,
$$ \lambda_n = \frac{2L}{n}, \qquad f_n = \frac{nv}{2L}, \qquad n = 1, 2, 3, \dots $$ {#eq:stw-open-tube}
với đủ mọi họa âm. Một ống kín một đầu có một nút ở đầu kín và một bụng ở đầu hở. Từ một nút đến bụng kế tiếp là một phần tư bước sóng, nên chiều dài ống phải chứa một số lẻ phần tư bước sóng, $L = \lambda/4, 3\lambda/4, 5\lambda/4, \dots$:
$$ \lambda_n = \frac{4L}{n}, \qquad f_n = \frac{nv}{4L}, \qquad n = 1, 3, 5, \dots $$ {#eq:stw-closed-tube}
Ống kín chỉ có các [họa âm bậc lẻ]{.idx key="họa âm!bậc lẻ"}, và tần số cơ bản của nó bằng một nửa tần số cơ bản của một ống hở cùng chiều dài, tức thấp hơn một quãng tám.

::: example ex:stw-closed-tube (Một ống nghiệm)
Một ống nghiệm có chiều dài $L = \qty{0.30}{m}$ và bán kính $r = \qty{1.0}{cm}$, và phòng ở \qty{20}{°C}, nên $v = \qty{343}{m/s}$. Trước hết hãy ước lượng: bước sóng cơ bản bằng bốn lần chiều dài, khoảng \qty{1.2}{m}, và $340/1{,}2$ gần bằng \qty{300}{Hz}. Tính chi tiết, @eq:stw-closed-tube cho
$$ f_1 = \frac{v}{4L} = \qty{286}{Hz} . $$
Các mode tiếp theo ở ba lần và năm lần $f_1$, gần \qty{860}{Hz} và \qty{1430}{Hz}. [Hiệu chỉnh đầu ống]{.idx key="hiệu chỉnh đầu ống"} ở dưới đây làm cả ba tần số giảm khoảng hai phần trăm.
:::

## Hiệu chỉnh đầu ống {#sec:stw-end-correction}

Một ống thật phát ra âm hơi thấp hơn so với các công thức này, như thể nó dài hơn chiều dài thật. Nguyên nhân nằm ở đầu hở. Lớp không khí ngay ngoài miệng ống vẫn chuyển động cùng với không khí bên trong, nên bụng nằm hơi ra ngoài đầu ống một chút. Với một ống hẹp bán kính $r$ có thành mỏng, năm 1948 [Levine]{.idx key="Levine, Harold"} và [Schwinger]{.idx key="Schwinger, Julian"} đã tính được rằng bụng nằm ngoài đầu ống một đoạn $0{,}61r$ [@levine1948]. Vậy ống như dài thêm khoảng $0{,}6r$ ở mỗi đầu hở, và các công thức ở trên vẫn đúng với chiều dài
$$ L_\mathrm{eff} = L + 0.6r $$ {#eq:stw-end-correction}
cho ống có một đầu hở, và $L + 1{,}2r$ cho ống có hai đầu hở. Với ống nghiệm của @ex:stw-closed-tube, $L_\mathrm{eff} = \qty{0.306}{m}$ và tần số cơ bản là $v/(4L_\mathrm{eff}) = \qty{280}{Hz}$. @lab:stw-string-tube đo các chiều dài mà tại đó ống kêu to, với nhiều âm khác nhau. Phần hiệu chỉnh như nhau ở mọi chiều dài, nên nó bị triệt tiêu trong hiệu của hai chiều dài, và phép khớp với mọi chiều dài cho ta giá trị của nó. @fig:stw-end-correction cho thấy bụng nằm ở đâu.

::: figure fig:stw-end-correction {fig=m2-08-end-correction width=0.9}
Một ống bán kính $r$ kín ở đáy, vẽ đúng tỉ lệ, cùng với độ dịch chuyển lớn nhất của không khí trong mode cơ bản của nó. Bụng nằm phía trên đầu hở một khoảng $0{,}6r$. Hãy so sánh chiều dài của ống với một phần tư bước sóng.
:::

## Sáo, kèn clarinet và chai {#sec:stw-instruments}

Một cây sáo là một ống hở hai đầu: người chơi thổi ngang qua một lỗ gần một đầu, lỗ này thông với không khí trong phòng. Một cây kèn clarinet là một ống có chiều dài gần như vậy, nhưng lưỡi gà ở miệng kèn đóng mở đầu ống và đóng vai trò một đầu kín. @eq:stw-open-tube và @eq:stw-closed-tube dự đoán hai điểm khác biệt, và cả hai đều nghe thấy được. Thứ nhất, nốt thấp nhất của kèn clarinet thấp hơn khoảng một quãng tám so với nốt thấp nhất của một cây sáo cùng chiều dài. Thứ hai, các nốt thấp của kèn clarinet yếu ở các họa âm bậc chẵn, điều này cho chúng âm thanh rỗng đặc trưng, trong khi sáo có đủ mọi họa âm. Người chơi thổi mạnh hơn thì nhạc cụ nhảy lên mode kế tiếp: sáo nhảy lên một quãng tám, tới $2f_1$, còn kèn clarinet nhảy lên $3f_1$, tức một quãng tám cộng một quãng năm. @fig:stw-flute-clarinet so sánh hai tập hợp mode này.

::: figure fig:stw-flute-clarinet {fig=m2-08-flute-clarinet width=1}
(a) Một cây sáo coi như một ống hở hai đầu và một cây kèn clarinet coi như một ống cùng chiều dài kín ở chỗ lưỡi gà. (b) Tần số các mode của chúng với một ống dài \qty{0.60}{m} ở \qty{20}{°C}. Hãy đếm số mode của mỗi nhạc cụ dưới \qty{1500}{Hz}, và tìm tần số mà mỗi nhạc cụ nhảy lên khi người chơi thổi mạnh hơn.
:::

Một cái chai có cổ hẹp không phải là một cái ống. Khi bạn thổi ngang qua miệng chai, không khí trong cổ chai chuyển động như một khối duy nhất gắn trên lò xo là không khí trong thân chai, và Chương 1 đã tìm ra tần số của nó (@sec:sho-examples). Chỉ một cái chai không có cổ, như ống nghiệm hay một cái cốc cao, mới tuân theo @eq:stw-closed-tube. Các nhạc cụ thật còn có thêm các lỗ, một loa kèn và một thân hình nón, những thứ làm dịch chuyển các mode; tập M6 nghiên cứu chúng.

::: check chk:stw-air-columns
1. Tìm tần số cơ bản của một ống dài \qty{0.50}{m} ở \qty{20}{°C}, khi ống hở hai đầu và sau đó khi ống kín một đầu. Bỏ qua hiệu chỉnh đầu ống.
2. Cho các tỉ số tần số của ba mode đầu tiên của một ống kín một đầu.
3. Một cây sáo được chỉnh âm trong một phòng ở \qty{20}{°C} rồi được chơi ngoài trời ở \qty{0}{°C}. Độ cao của nó thay đổi theo tỉ lệ bao nhiêu, nếu không khí trong sáo có nhiệt độ bằng nhiệt độ bên ngoài?
:::
