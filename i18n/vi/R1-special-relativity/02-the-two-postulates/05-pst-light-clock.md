---
title: Đồng hồ ánh sáng
source: content/R1-special-relativity/02-the-two-postulates/05-pst-light-clock.md
source_hash: "83e102f6"
translator: agent
reviewed_by: ""
---

Độ trễ của @sec:pst-simultaneity dựa trên một giả thiết: đồng hồ trong toa tàu giữ nguyên nhịp khi chuyển động. Có đúng vậy không? Đồng hồ ánh sáng của @sec:pst-clocks trả lời được, vì tiên đề thứ hai cho biết ánh sáng trong nó đi thế nào trong mọi hệ quy chiếu. Câu trả lời là một hệ số sẽ có mặt trong mọi chương sau chương này.

## Đồng hồ hai gương

Hai gương đặt đối diện nhau, cách nhau $L$, và một xung ánh sáng nảy qua lại giữa chúng. Mỗi lần xung trở về gương dưới, bộ đếm cộng thêm một. Trong hệ quy chiếu của đồng hồ, mỗi lượt đi và về mất

$$
T_0 = \frac{2L}{c} .
$$ {#eq:pst-tick-rest}

Đó là nhịp của đồng hồ khi đứng yên. Với $L = \qty{0.15}{m}$, nhịp là $0{,}30/c = \qty{1.0}{ns}$, như ở @sec:pst-clocks.

Bây giờ đặt đồng hồ vào toa tàu, gương này ở trên gương kia. Khi đó ánh sáng chạy vuông góc với chuyển động. Hành khách không thấy gì mới. Trong hệ quy chiếu của cô, đồng hồ đứng yên, ánh sáng đi thẳng lên rồi thẳng xuống, và mỗi nhịp vẫn mất $T_0$. Điều này suy ra từ tiên đề thứ nhất. Nếu đồng hồ ánh sáng tích tắc theo nhịp khác trong toa tàu chạy êm, nó sẽ cho hành khách biết tốc độ của cô.

## Nhịp đồng hồ nhìn từ sân ga

Với người trên sân ga, hai gương chuyển động ngang trong lúc ánh sáng ở giữa chúng. Ánh sáng rời gương dưới, và gặp gương trên khi đồng hồ đã tiến lên phía trước. Rồi nó đi xuống và gặp gương dưới ở chỗ còn xa hơn nữa. Đường đi của nó là hai cạnh xiên của một tam giác, như trong @fig:pst-light-clock.

::: figure fig:pst-light-clock {fig=r1-02-light-clock width=1 interactive=pst-light-clock}
Đồng hồ ánh sáng có hai gương cách nhau \qty{0.15}{m}, trong hai hệ quy chiếu. (a) Trong hệ quy chiếu của chính nó, ánh sáng đi lên rồi đi xuống, và mỗi nhịp mất $T_0 = \qty{1.0}{ns}$. (b) Trên sân ga, đồng hồ chuyển động sang phải với tốc độ $0{,}6c$. Trong một nhịp nó đi được \qty{0.225}{m}. Ánh sáng chạy dọc hai cạnh xiên, mỗi cạnh dài \qty{0.1875}{m}, và mỗi nhịp mất $T = \qty{1.25}{ns}$. Trong hình động, hãy chọn tốc độ của đồng hồ.
:::

Hai điều xác định chiều dài đường đi. Thứ nhất, theo tiên đề thứ hai, ánh sáng đi với tốc độ $c$ dọc mỗi cạnh xiên. Quả bóng ném trong toa tàu được cộng thêm tốc độ của toa, nhưng ánh sáng thì không. Thứ hai, khoảng cách $L$ giữa hai gương trên sân ga cũng bằng trong toa tàu. Chiều dài vuông góc với chuyển động không thể thay đổi, vì một lí do được nêu ngay sau khung dưới đây.

::: derivation der:pst-tick (Nhịp của đồng hồ ánh sáng chuyển động)
Gọi $T$ là một nhịp đo bằng các đồng hồ của sân ga. Trong nửa nhịp, ánh sáng chạy dọc một cạnh xiên, quãng đường $cT/2$. Cũng trong thời gian ấy, đồng hồ tiến lên $vT/2$. Chiều cao của tam giác là $L$. Theo định lí Pythagoras,

$$
\left(\frac{cT}{2}\right)^2 = L^2 + \left(\frac{vT}{2}\right)^2 .
$$

Vậy $(c^2 - v^2)\,T^2 = 4L^2$, và với @eq:pst-tick-rest

$$
T = \frac{2L}{c\sqrt{1 - v^2/c^2}} = \frac{T_0}{\sqrt{1 - v^2/c^2}} .
$$ {#eq:pst-tick-moving}
:::

Vì sao $L$ không thể thay đổi? Dựng đứng hai thanh bằng nhau, một trên sân ga và một trong toa tàu, và gắn ở đầu mỗi thanh một chiếc chổi sơn. Khi toa tàu đi qua, mỗi chiếc chổi quệt lên thanh kia. Giả sử thanh chuyển động bị ngắn lại. Trên sân ga, chổi của thanh trong toa khi đó lướt qua thấp hơn đỉnh của thanh trên sân ga và để lại vết sơn trên thanh ấy. Theo tiên đề thứ nhất, hành khách cũng có thể nói như vậy về thanh trên sân ga, vì với cô thanh ấy chuyển động. Với cô, thanh trên sân ga ngắn hơn, nên chổi của cô lướt qua phía trên nó và không để lại vết. Mọi hệ quy chiếu phải đồng ý với nhau là có vết sơn hay không, nên thanh chuyển động không ngắn đi. Lập luận ấy cũng loại trừ trường hợp thanh dài ra. Dọc theo chuyển động, lập luận này không dùng được, và Chương 3 cho thấy điều gì xảy ra ở đó.

::: example ex:pst-light-clock (Đồng hồ ánh sáng trong toa tàu chạy nhanh)
*Bài toán.* Đồng hồ ánh sáng của @fig:pst-light-clock có $L = \qty{0.15}{m}$ và đi trong toa tàu của @sec:pst-simultaneity với tốc độ $v = 0{,}6c$. Theo các đồng hồ của sân ga, mỗi nhịp mất bao lâu?

*Lời giải.* Khi đứng yên, $T_0 = 0{,}30/c = \qty{1.0007}{ns}$. Với $v/c = 0{,}6$ thì $\sqrt{1 - 0{,}36} = 0{,}8$, nên @eq:pst-tick-moving cho

$$
T = \frac{\qty{1.0007}{ns}}{0.8} = \qty{1.2509}{ns} .
$$

Đồng hồ chuyển động mất \qty{1.25}{ns} cho một nhịp mà khi đứng yên chỉ mất \qty{1.00}{ns}.

*Kiểm tra.* Trong nửa nhịp, \qty{0.6254}{ns}, đồng hồ đi được $0{,}6c \times \qty{0.6254}{ns} = \qty{0.1125}{m}$. Khi đó cạnh xiên dài $\sqrt{0{,}15^2 + 0{,}1125^2} = \qty{0.1875}{m}$. Ánh sáng đi hết quãng ấy trong $0{,}1875/c = \qty{0.6254}{ns}$, đúng nửa nhịp, như phải thế. Các cạnh của tam giác tỉ lệ $3 : 4 : 5$.
:::

## Hệ số Lorentz

Hệ số trong @eq:pst-tick-moving chỉ phụ thuộc vào tốc độ. Nó sẽ có mặt trong sự giãn thời gian, sự co độ dài, phép biến đổi Lorentz, và trong năng lượng và động lượng. Vì thế nó được đặt tên và có kí hiệu riêng. **Hệ số Lorentz** của tốc độ $v$ là

$$
\gamma = \frac{1}{\sqrt{1 - v^2/c^2}} = \frac{1}{\sqrt{1 - \beta^2}} , \qquad \beta = \frac{v}{c} .
$$ {#eq:pst-gamma}

Với kí hiệu này, @eq:pst-tick-moving trở thành $T = \gamma\,T_0$. Hệ số bằng 1 khi đứng yên và lớn hơn 1 ở mọi tốc độ khác. Ở $\beta = 0{,}6$ nó bằng $1/0{,}8 = 1{,}25$, và ở $\beta = 0{,}8$ nó bằng $1/0{,}6 = 1{,}67$. Khi $v$ tới gần $c$, căn thức tiến về không và $\gamma$ tăng không giới hạn (@fig:pst-gamma). Tại $v = c$ công thức không có giá trị. Chương 8 cho thấy không vật nào có khối lượng đạt tới tốc độ ấy.

Đồng hồ ánh sáng là loại đồng hồ khác thường, vậy kết quả có chỉ đúng với đồng hồ ánh sáng không? Đặt một chiếc đồng hồ thạch anh cạnh đồng hồ ánh sáng trong toa tàu. Trong toa, hai đồng hồ chạy cùng nhịp, như khi ở nhà. Nếu trên sân ga đồng hồ thạch anh chạy theo nhịp khác, thì ở đó hai đồng hồ sẽ lệch dần nhau. Khi ấy hành khách có thể so chúng và biết được tốc độ của mình, trái với tiên đề thứ nhất. Vậy với sân ga, mọi đồng hồ trong toa đều chạy chậm theo hệ số $\gamma$: đồng hồ đeo tay, nguyên tử, tim người. Đó là một phát biểu về thời gian, không phải về đồng hồ. Chương 3 gọi nó là sự giãn thời gian và kiểm tra nó bằng muon.

## Từ ô tô tới LHC

Ở các tốc độ thường ngày, $\gamma$ rất gần 1, và phần vượt quá 1 dễ đọc hơn. Chuỗi $(1 - x)^{-1/2} = 1 + \tfrac{1}{2}x + \cdots$ với $x$ nhỏ (math3:N1) cho

$$
\gamma - 1 \approx \frac{\beta^2}{2} \qquad (\beta \ll 1) .
$$ {#eq:pst-gamma-small}

| Vật | Tốc độ | $\beta$ | $\gamma$ |
| --- | --- | --- | --- |
| Ô tô | \qty{30}{m/s} | $1{,}0 \times 10^{-7}$ | $1 + 5{,}0 \times 10^{-15}$ |
| Máy bay phản lực chở khách | \qty{250}{m/s} | $8{,}3 \times 10^{-7}$ | $1 + 3{,}5 \times 10^{-13}$ |
| Vệ tinh GPS | \qty{3.87}{km/s} | $1{,}29 \times 10^{-5}$ | $1 + 8{,}3 \times 10^{-11}$ |
| Muon trong tia vũ trụ | | $0{,}998$ | $15{,}8$ |
| Proton của LHC | | $1 - 9{,}5 \times 10^{-9}$ | $7250$ |

::: example ex:pst-gamma-values (Hệ số Lorentz từ máy bay tới LHC)
*Bài toán.* Tìm $\gamma$ của máy bay phản lực chở khách bay với $v = \qty{250}{m/s}$, của vệ tinh GPS với $v = \qty{3.87}{km/s}$ và của muon với $\beta = 0{,}998$. Tốc độ của proton của LHC kém $c$ là $9{,}5$ phần tỉ. Tìm cả $\gamma$ của nó.

*Lời giải.* Với máy bay, $\beta = 250/(2{,}998 \times 10^8) = 8{,}34 \times 10^{-7}$. Khi đó @eq:pst-gamma-small cho $\gamma - 1 = 3{,}5 \times 10^{-13}$. Với vệ tinh, $\beta = 3870/(2{,}998 \times 10^8) = 1{,}29 \times 10^{-5}$, và $\gamma - 1 = 8{,}3 \times 10^{-11}$. Muon quá nhanh để dùng chuỗi, nên dùng @eq:pst-gamma:

$$
\gamma = \frac{1}{\sqrt{1 - 0.998^2}} = \frac{1}{\sqrt{0.003996}} = 15.8 .
$$

Với proton, viết $1 - \beta^2 = (1 - \beta)(1 + \beta) \approx 2(1 - \beta) = 1{,}9 \times 10^{-8}$. Vậy $\gamma = 1/\sqrt{1{,}9 \times 10^{-8}} = 7250$.

*Kiểm tra.* Với máy bay, $\beta^2 = 7{,}0 \times 10^{-13}$. Máy tính bỏ túi giữ mười chữ số sẽ cho $1 - \beta^2 = 1$ và $\gamma = 1$, vì phần vượt quá nằm ở chữ số thứ mười ba. Ở đó chuỗi là cách tính dùng được. Với proton, năng lượng \qty{6.8}{TeV} chia cho năng lượng nghỉ \qty{0.938}{GeV} cũng cho khoảng 7250, như Chương 8 giải thích.
:::

::: figure fig:pst-gamma {fig=r1-02-gamma width=1}
Hệ số Lorentz. (a) $\gamma$ theo $\beta$ từ 0 tới $0{,}995$. Các chấm đánh dấu $\beta = 0{,}6$; $0{,}8$; $0{,}9$ và $0{,}99$, với $\gamma = 1{,}25$; $1{,}67$; $2{,}29$ và $7{,}09$. Đường đứt nét là $\beta = 1$. (b) $\gamma - 1$ theo $\beta$ trên thang logarit, với ô tô, máy bay, vệ tinh GPS và muon của bảng. Đường đứt nét màu đen, vẽ đè lên đường cong, là $\beta^2/2$. Dưới $\beta = 0{,}1$ nó lệch khỏi đường cong không quá một phần trăm, và gần $\beta = 1$ đường cong tách khỏi nó.
:::

Những giá trị rất nhỏ ấy có ý nghĩa. Đồng hồ trên vệ tinh GPS mất $8{,}3 \times 10^{-11}$ của mỗi giây so với mặt đất. Trong một ngày \qty{86400}{s}, phần mất ấy cộng lại thành \qty{7.2}{\micro s}. Ánh sáng đi được \qty{2.2}{km} trong thời gian đó, và vị trí do GPS cho sẽ trôi đi hàng kilômét mỗi ngày. Lực hấp dẫn làm đồng hồ vệ tinh chạy nhanh thêm nhiều hơn thế, và tổng cộng đồng hồ nhanh hơn \qty{38}{\micro s} mỗi ngày [@ashby2003]. Chương 12 giải thích phần nhanh thêm do hấp dẫn. Hệ thống hiệu chỉnh cả hai hiệu ứng.

::: check chk:pst-light-clock
1. Đồng hồ ánh sáng có hai gương cách nhau \qty{0.30}{m}. Tìm nhịp của nó khi đứng yên, và nhịp của nó trên sân ga khi nó chuyển động với tốc độ $0{,}6c$.
2. Tìm $\gamma$ ở $\beta = 0{,}28$.
3. Trạm Vũ trụ Quốc tế bay với tốc độ \qty{7.7}{km/s}. Chỉ xét tốc độ, tìm $\gamma - 1$, và thời gian các đồng hồ của trạm chậm đi so với mặt đất trong một ngày \qty{86400}{s}.
4. Hành khách có thấy đồng hồ ánh sáng trong toa của mình chạy chậm không?
:::
