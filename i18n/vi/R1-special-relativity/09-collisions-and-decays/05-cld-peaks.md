---
title: "Các đỉnh: J/ψ, Υ và Z trong các cặp muon"
source: content/R1-special-relativity/09-collisions-and-decays/05-cld-peaks.md
source_hash: "225bdcc6"
translator: agent
reviewed_by: ""
---

Phổ ở đầu chương có các đỉnh tại những chỗ khối lượng bất biến của hai muon bằng khối lượng của một hạt đã phân rã thành chúng. Mục này hỏi điều gì quyết định độ rộng của một đỉnh, một phép khớp tìm tâm của đỉnh như thế nào, và các tâm ấy gần khối lượng của Nhóm Dữ liệu Hạt đến đâu.

## Độ rộng của một đỉnh

Một hạt phân rã không có một khối lượng sắc nét duy nhất. Nếu nó sống trung bình trong thời gian $\tau$, năng lượng nghỉ của nó trải ra trên một độ rộng

$$
\Gamma = \frac{\hbar}{\tau} ,
$$ {#eq:cld-width}

và khối lượng bất biến của các hạt con tuân theo đường cong

$$
N(M) \propto \frac{(\Gamma/2)^2}{(Mc^2 - M_0 c^2)^2 + (\Gamma/2)^2} ,
$$ {#eq:cld-bw}

có đỉnh tại khối lượng $M_0$ và giảm còn một nửa chiều cao tại $M_0 c^2 \pm \Gamma/2$. Vậy $\Gamma$ là độ rộng toàn phần tại nửa chiều cao đỉnh. Hạt Z có $\Gamma = \qty{2.4955}{GeV}$ [@navas2024], và @eq:cld-width cho $\tau = \qty{6.582e-25}{GeV.s}/\qty{2.4955}{GeV} = \qty{2.64e-25}{s}$, đúng thời gian sống nêu ở đầu chương. Hạt J/ψ hẹp hơn nhiều, $\Gamma = \qty{92.6}{keV}$, và sống $\qty{7.1e-21}{s}$. Hạt Υ(1S) có $\Gamma = \qty{54.0}{keV}$ và sống $\qty{1.2e-20}{s}$.

## Độ rộng do máy dò thêm vào

CMS đo động lượng của mỗi muon từ độ cong của vết hạt trong từ trường, với sai số khoảng một phần trăm ở các năng lượng này. Sai số ấy truyền sang $M$. Một đỉnh trong dữ liệu là đường cong của @eq:cld-bw bị sai số này làm nhòe đi, và một đường hình chuông có độ rộng $\sigma$ mô tả được sự nhòe ấy. Ở đây $\sigma$ không phải là độ rộng toàn phần: một đường hình chuông giảm còn một nửa chiều cao ở cách tâm $1{,}18\sigma$, nên độ rộng toàn phần tại nửa chiều cao đỉnh của nó là $2{,}35\sigma$. Với hạt J/ψ, $\sigma$ gấp 335 lần độ rộng tự nhiên $\Gamma$, nên đỉnh chỉ cho thấy máy dò.

@fig:cld-peaks vẽ ba vùng của phổ với các khoảng có độ rộng cố định, và một đường khớp cho mỗi vùng: một đường hình chuông trên một phông thẳng. Phép khớp làm cho tổng các bình phương độ lệch, mỗi bình phương chia cho số đếm, nhỏ nhất có thể.

::: figure fig:cld-peaks {fig=r1-09-peaks width=1 interactive=cld-peaks}
Ba vùng của phổ CMS ở @fig:cld-opening với các khoảng có độ rộng cố định, và đường khớp gồm các đường hình chuông trên một phông thẳng. (a) Hạt J/ψ, với các khoảng rộng \qty{10}{MeV}. (b) Ba trạng thái Υ, với các khoảng rộng \qty{40}{MeV}. (c) Hạt Z, với các khoảng rộng \qty{0.5}{GeV}. Các vạch trên trục đánh dấu khối lượng theo Nhóm Dữ liệu Hạt [@navas2024].
:::

Các phép khớp cho các tâm và độ rộng sau:

| đỉnh | $Mc^2$ theo phép khớp (GeV) | $\sigma$ (GeV) | $\sigma/M$ | Nhóm Dữ liệu Hạt (GeV) |
|---|---|---|---|---|
| J/ψ | $3{,}0936 \pm 0{,}0004$ | 0,031 | 1,0 % | 3,0969 |
| Υ(1S) | $9{,}447 \pm 0{,}003$ | 0,102 | 1,1 % | 9,4604 |
| Υ(2S) | $10{,}003 \pm 0{,}009$ | | | 10,0234 |
| Υ(3S) | $10{,}343 \pm 0{,}011$ | | | 10,3551 |
| Z | $90{,}83 \pm 0{,}04$ | 2,09 | 2,3 % | 91,188 |

Với hạt Z, $\sigma$ theo phép khớp chứa cả hai độ rộng. Độ rộng toàn phần tại nửa chiều cao đỉnh của nó, $2{,}35 \times 2{,}09 = \qty{4.9}{GeV}$, xấp xỉ gấp đôi độ rộng tự nhiên \qty{2.50}{GeV}, và phần còn lại do máy dò thêm vào. Trên phông, đỉnh J/ψ chứa khoảng 6500 sự kiện, đỉnh Υ(1S) khoảng 2400 và đỉnh Z khoảng 4000.

## Các tâm gần đến đâu

Mọi tâm đều nằm dưới khối lượng của Nhóm Dữ liệu Hạt: thấp hơn 0,11 phần trăm với J/ψ, 0,14 phần trăm với Υ(1S) và 0,40 phần trăm với Z. Các sai số thống kê nhỏ hơn những khoảng chênh này. Có hai hiệu ứng đẩy các tâm xuống. Đôi khi các muon phát ra một photon khi bay đi, và photon ấy mang một phần năng lượng ra khỏi cặp. Ngoài ra, động lượng trong tệp dạy học này không được hiệu chuẩn như cho một phép đo được công bố. Hồ sơ của tệp ghi rằng các tệp này không phù hợp cho một phân tích đầy đủ [@mccauley2017].

Hiệu các khối lượng ít nhạy hơn với một sai số chung về thang đo. Phép khớp đặt Υ(2S) cao hơn Υ(1S) \qty{0.556}{GeV}, so với \qty{0.563}{GeV} theo Nhóm Dữ liệu Hạt, và đặt Υ(3S) cao hơn Υ(1S) \qty{0.896}{GeV}, so với \qty{0.895}{GeV}.

## Ba khám phá

Hai bức thư trong cùng một số tạp chí tháng 12 năm 1974 công bố hạt J/ψ. Ở Brookhaven, một chùm proton bắn vào beryllium tạo ra các cặp electron với một đỉnh hẹp tại \qty{3.1}{GeV} [@aubert1974]. Ở SLAC, một máy va chạm electron và positron tìm thấy một đỉnh sắc trong tần suất va chạm tại \qty{3.105}{GeV} [@augustin1974]. Năm 1977 ở Fermilab, các proton \qty{400}{GeV} bắn vào hạt nhân tạo ra 9000 cặp muon trên \qty{5}{GeV}, với một đỉnh tại \qty{9.5}{GeV}, đó là hạt Υ [@herb1977]. Năm 1983, máy va chạm proton và phản proton của CERN tạo ra hạt Z, được thấy qua bốn cặp electron và một cặp muon gần \qty{95}{GeV} [@arnison1983]. Mỗi khám phá là một đỉnh trong một khối lượng bất biến, tính như ở @sec:cld-invariant-mass.

::: check chk:cld-peaks
1. Hạt ψ(2S) có $\Gamma = \qty{0.293}{MeV}$. Tìm thời gian sống của nó.
2. Một đỉnh tại \qty{3.1}{GeV} có độ rộng $\sigma = \qty{31}{MeV}$ trong dữ liệu. Đó có phải là độ rộng tự nhiên của nó không? Hãy giải thích.
3. Vì sao một sai số chung cỡ vài phần nghìn trong mọi động lượng làm dịch các tâm của đỉnh, nhưng hầu như không làm thay đổi hiệu khối lượng giữa Υ(2S) và Υ(1S)?
:::
