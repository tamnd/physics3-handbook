---
title: Cấp sao
source: content/A1-astronomy/04-light-and-telescopes/02-tel-magnitudes.md
source_hash: "a2315816"
translator: agent:m1ch12
reviewed_by: ""
---

Các nhà thiên văn hiếm khi cho ánh sáng của một ngôi sao theo oát trên mét vuông. Thay vào đó, họ cho một cấp sao, trên một thang đo còn cổ hơn kính thiên văn. Thang này chạy ngược, và nó là một lôgarit, nên cần dùng nó cẩn thận. Thang đó từ đâu ra, tính toán với nó thế nào, và nó gắn với thông lượng ra sao?

## Sáu hạng

Thang này bắt đầu từ mắt thường. Khoảng năm 150 CN, Ptolemy liệt kê hơn một nghìn ngôi sao trong cuốn *Almagest*, mỗi sao cùng vị trí trên bầu trời và độ sáng của nó [@ptolemy1998]. Ông xếp các sao vào sáu hạng, hay sáu cấp. Các sao sáng nhất thuộc cấp một, và các sao mờ nhất mà ông thấy được thuộc cấp sáu. Danh mục của ông có thể bắt nguồn từ Hipparchus, ba thế kỉ trước đó, nhưng danh mục của Hipparchus đã thất lạc.

@fig:tel-orion cho thấy các sao của chòm Lạp Hộ cùng cấp sao hiện đại của chúng trong dải $V$, mà mục này định nghĩa ở phần dưới. Hình có mọi sao của danh mục đến cấp 4,5 trong vùng trời đó. Rigel và Betelgeuse gần cấp 0, ba sao của thắt lưng gần cấp 2, và Meissa, sao mờ nhất được ghi tên, ở cấp 3,54. Thang đo vẫn chạy ngược: cấp sao càng lớn thì sao càng mờ.

::: figure fig:tel-orion {fig=a1-04-orion width=0.7}
Các sao sáng của chòm Lạp Hộ như thấy từ Trái Đất, với phía đông ở bên trái. Diện tích của mỗi chấm tăng theo độ sáng của sao. Hàng chấm bên dưới bản đồ cho kích thước ứng với các cấp sao 0 đến 4. Chín sao được ghi cấp sao trong dải $V$ theo Danh mục Sao sáng [@hoffleit1991]. Mọi sao của danh mục đến cấp 4,5 trong vùng trời đó đều được vẽ.
:::

Nhưng các hạng của những danh mục cổ không phải là những bước đều nhau của thông lượng. Vào thế kỉ mười chín, các nhà thiên văn đo ánh sáng của những sao đã biết hạng. Họ thấy rằng mỗi hạng mờ hơn hạng trước một tỉ số gần như cố định, gần bằng 2,5. Năm 1856, Norman Pogson đề nghị cố định tỉ số này, sao cho năm cấp sao đúng bằng một hệ số 100 của thông lượng [@pogson1856]. Quy tắc của ông giữ các hạng cũ gần như ở nguyên chỗ, và nó vẫn được dùng đến nay.

## Tỉ số Pogson

::: derivation der:tel-magnitude-difference (Hiệu cấp sao của hai ngôi sao)
Giả sử hai ngôi sao cho các thông lượng $F_{X,1}$ và $F_{X,2}$ ở Trái Đất trong cùng một dải $X$, và có các cấp sao $m_{X,1}$ và $m_{X,2}$. Quy tắc Pogson đòi hỏi mỗi bước một cấp sao là cùng một hệ số thông lượng, và năm bước tạo thành hệ số 100. Khi đó một cấp sao là hệ số $100^{1/5} = 10^{0{,}4} = 2{,}512$. Một hiệu $m_{X,1} - m_{X,2}$ cấp sao là chừng ấy bước, và sao mờ hơn có cấp sao lớn hơn, nên
$$ \frac{F_{X,2}}{F_{X,1}} = 10^{0.4 (m_{X,1} - m_{X,2})} . $$ {#eq:tel-flux-ratio}
Lấy lôgarit cơ số 10 của hai vế, rồi nhân với $-2{,}5$:
$$ m_{X,1} - m_{X,2} = -2.5 \log_{10} \frac{F_{X,1}}{F_{X,2}} . $$ {#eq:tel-magnitude-difference}
:::

Số $m_X$ là **cấp sao biểu kiến** của một ngôi sao trong dải $X$. Nó đo thông lượng ở Trái Đất trên thang lôgarit, và lớn hơn với sao mờ hơn. Chữ "biểu kiến" nói rằng nó đo ánh sáng đến được đây, chứ không phải ánh sáng mà ngôi sao phát ra. Chỉ số $X$ gọi tên dải bước sóng mà trong đó thông lượng được đo, và mục này quay lại với nó ở phần dưới. Một sao sáng hơn cấp 0 có cấp sao âm: Sirius, sao sáng nhất của bầu trời đêm, có $m_V = -1{,}46$.

@fig:tel-magnitude-ratio vẽ @eq:tel-flux-ratio, và trên thang lôgarit của thông lượng, đường này thẳng. Một hiệu 2,5 cấp sao là hệ số 10, năm cấp sao là hệ số 100, và mười cấp sao là hệ số $10^4$. Có hai con số nên nhớ: một cấp sao là hệ số chừng 2,5, và hệ số 2 của thông lượng là $2{,}5 \log_{10} 2 = 0{,}75$ cấp sao.

::: figure fig:tel-magnitude-ratio {fig=a1-04-magnitude-ratio width=0.8 interactive=tel-magnitudes}
Tỉ số thông lượng của hai ngôi sao theo hiệu cấp sao của chúng, @eq:tel-flux-ratio, trên thang lôgarit. Một cấp sao là hệ số 2,512, và mỗi 2,5 cấp sao là hệ số 10. Điểm đánh dấu là Sirius so với Polaris (@ex:tel-sirius-polaris).
:::

::: example ex:tel-sirius-polaris (Sirius và Polaris)
Trong dải $V$, Sirius cho thông lượng $F_{V,1} = \qty{1.24e-8}{W/m^2}$ ở Trái Đất, và Polaris cho $F_{V,2} = \qty{5.04e-10}{W/m^2}$. Tìm hiệu cấp sao của chúng. Sao nào trông sáng hơn?

Theo @eq:tel-magnitude-difference,
$$ m_{V,1} - m_{V,2} = -2.5 \log_{10} \frac{\qty{1.24e-8}{W/m^2}}{\qty{5.04e-10}{W/m^2}} = -2.5 \log_{10} 24.6 = -3.48 . $$
Sirius có cấp sao nhỏ hơn, nên nó trông sáng hơn, hơn 3,48 cấp sao. Danh mục Sao sáng cho $m_V = -1{,}46$ với Sirius và $m_V = 2{,}02$ với Polaris [@hoffleit1991], hiệu của chúng cũng là 3,48. Hai thông lượng trên được suy ra từ các cấp sao này qua điểm không của @eq:tel-zero-point ở phần dưới. Polaris nổi tiếng vì vị trí gần cực, chứ không phải vì độ sáng của nó.
:::

## Cộng ánh sáng của hai ngôi sao

Cấp sao không cộng được; thông lượng thì cộng được. Hai sao quá gần nhau để thấy tách rời cho tổng thông lượng của chúng. Để tìm cấp sao của cặp sao, hãy chuyển mỗi cấp sao thành một thông lượng, cộng các thông lượng lại, rồi chuyển tổng trở lại thành một cấp sao. Theo @eq:tel-flux-ratio, một sao cấp $m_X$ cho thông lượng gấp $10^{-0{,}4 m_X}$ lần thông lượng của một sao cấp 0. Vậy hai sao có cấp $m_{X,1}$ và $m_{X,2}$ cộng lại có cấp sao
$$ m_X = -2.5 \log_{10} \left( 10^{-0.4 m_{X,1}} + 10^{-0.4 m_{X,2}} \right) . $$ {#eq:tel-sum}

::: example ex:tel-double-star (Hai ngôi sao của Alpha Centauri)
Với mắt thường, Alpha Centauri là một ngôi sao. Một kính thiên văn nhỏ tách nó thành sao A, với $m_{V,1} = -0{,}01$, và sao B, với $m_{V,2} = 1{,}33$ [@hoffleit1991]. Tìm cấp sao của cặp sao.

Theo đơn vị là thông lượng của một sao cấp 0, hai thông lượng là
$$ 10^{-0.4 \times (-0.01)} = 1.009 , \qquad 10^{-0.4 \times 1.33} = 0.294 , $$
và tổng của chúng là 1,303. Theo @eq:tel-sum,
<!-- phb:allow N002 the check reads log_10 as the natural log here; -2.5 log_10 1.303 is -0.29 -->
$$ m_V = -2.5 \log_{10} 1.303 = -0.29 . $$
Cặp sao sáng hơn sao A 0,28 cấp sao. Sao B thêm 29 phần trăm vào ánh sáng của sao A, @fig:tel-double-star, nhưng chưa đến một phần ba cấp sao.
:::

::: figure fig:tel-double-star {fig=a1-04-double-star width=0.5}
Ánh sáng của Alpha Centauri A và B và của cặp sao (@ex:tel-double-star). Ánh sáng được cho dưới dạng thông lượng theo đơn vị là thông lượng của một sao cấp 0. Các thông lượng cộng lại, $1{,}009 + 0{,}294 = 1{,}303$. Thang cấp sao bên phải không đều, và cặp sao ở $-0{,}29$.
:::

Hai sao bằng nhau cộng lại sáng hơn mỗi sao $2{,}5 \log_{10} 2 = 0{,}75$ cấp sao. Một sao đồng hành mờ ít làm thay đổi cấp sao: một sao mờ hơn 5 cấp sao thêm 1 phần trăm ánh sáng, tức 0,01 cấp sao.

## Dải và bộ lọc

Cấp sao phụ thuộc vào những màu ánh sáng mà đầu thu đếm được. Mắt, một tấm kính ảnh và một CCD mỗi thứ nhạy với một khoảng bước sóng khác nhau. Vậy một sao đỏ có thể trông sáng hơn với thứ này so với thứ khác. Vì thế mỗi cấp sao được đo qua một bộ lọc cho qua một khoảng bước sóng cố định, gọi là một **dải trắc quang**. Chỉ số $X$ của $m_X$ gọi tên dải đó.

@fig:tel-passbands cho thấy các dải $U$, $B$, $V$, $R$ và $I$ của hệ Johnson và Cousins, như Bessell đã định nghĩa [@bessell1990]. Hình cũng cho thấy dải rộng $G$ của tàu vũ trụ Gaia [@riello2021]. Dải $V$, viết tắt của visual, tức thị giác, đi theo mắt. Ở nửa đỉnh, nó cho qua ánh sáng từ chừng 510 đến 580 nm, và bước sóng trục của nó là 548 nm. $U$ nằm trong vùng tử ngoại gần, $B$ trong vùng lam, $R$ trong vùng đỏ và $I$ trong vùng hồng ngoại gần. Đường cong của $G$ là độ nhạy của cả thiết bị, với đỉnh bằng 0,72. Ở nửa đỉnh, nó cho qua ánh sáng từ chừng 400 đến 860 nm, nên nó gom nhiều ánh sáng hơn bất kì dải hẹp nào.

::: figure fig:tel-passbands {fig=a1-04-passbands width=1}
Độ truyền qua của các dải $U$, $B$, $V$, $R$ và $I$ của Bessell [@bessell1990], theo bước sóng, mỗi đường được co giãn để có đỉnh bằng 1. Đường nét đứt là độ nhạy của dải $G$ của Gaia, với đỉnh bằng 0,72 [@riello2021]. Các đường cong lấy từ Dịch vụ Đường cong Bộ lọc SVO [@svo2026].
:::

Cùng một ngôi sao có cấp sao khác nhau trong mỗi dải. Hiệu $m_B - m_V$, tức chỉ số màu $B - V$, phân biệt một sao xanh với một sao đỏ. Một sao đỏ cho ít ánh sáng trong $B$ hơn trong $V$, nên $B - V$ của nó lớn hơn. Rigel có $B - V = -0{,}03$ và Betelgeuse có $1{,}85$ [@hoffleit1991]. Chương 8 dùng chỉ số màu như một nhiệt kế của các sao.

## Điểm không

@eq:tel-magnitude-difference chỉ cố định các hiệu. Để cho mỗi ngôi sao một cấp sao riêng, mỗi dải cần một điểm không, tức thông lượng $F_{X,0}$ của một sao cấp 0 trong dải đó. Khi đó
$$ m_X = -2.5 \log_{10} \frac{F_X}{F_{X,0}} . $$ {#eq:tel-zero-point}
Trong hệ Johnson và Cousins, điểm không được đặt, một cách gần đúng, bởi sao Vega, có $m_V = 0{,}03$ [@hoffleit1991]. Với dải $V$, SVO cho điểm không là $\qty{3.63e-11}{W/m^2}$ trên mỗi nanômét bước sóng, trên một bề rộng hiệu dụng 89,3 nm [@svo2026]. Vậy một sao cấp 0 cho chừng $F_{V,0} = \qty{3.24e-9}{W/m^2}$ trong dải $V$.

Mặt Trời cho chừng $\qty{164}{W/m^2}$ trong dải $V$ ở 1 au, bằng 12 phần trăm toàn bộ thông lượng của nó [@svo2026]. Khi đó @eq:tel-zero-point cho $m_V = -2{,}5 \log_{10}(\qty{164}{W/m^2} / \qty{3.24e-9}{W/m^2}) = -26{,}76$ với Mặt Trời. JPL Horizons cho giá trị trung bình $-26{,}74$ trong năm 2027 [@horizons2026], gần với nó. Nhưng các hệ khác, như hệ AB của nhiều cuộc khảo sát hiện đại, dùng các điểm không khác. Vậy một cấp sao chỉ đầy đủ khi đi cùng dải và hệ của nó.

## Từ Mặt Trời đến các thiên hà mờ nhất

@fig:tel-ladder đặt một số cấp sao trên cùng một thang. Mặt Trời, ở $-26{,}7$, và trăng tròn, ở $-12{,}9$ lúc sáng nhất trong năm 2027, sáng hơn mọi ngôi sao rất nhiều. Sao Kim đạt $-4{,}6$, sáng hơn Sirius ở $-1{,}46$. Trong một bầu trời tối, mắt thấy các sao đến chừng cấp 6 [@fraknoi2022], và bài thực hành ở @sec:tel-dark-sky-lab đo giới hạn của bầu trời nơi bạn. Sao Diêm Vương, ở cấp 14,5, cần một kính thiên văn. Những ảnh chụp lâu nhất của JWST đạt tới các thiên hà chừng cấp 31, trên thang AB [@robertson2024].

::: figure fig:tel-ladder {fig=a1-04-ladder width=0.5}
Các cấp sao biểu kiến từ Mặt Trời đến các thiên hà mờ nhất, càng xuống càng mờ. Mặt Trời (giá trị trung bình trong năm 2027), trăng tròn, Sao Kim, Sao Mộc và Sao Diêm Vương (lúc sáng nhất trong năm 2027) lấy từ JPL Horizons [@horizons2026], trong dải $V$. Sirius, Vega và Polaris, cũng trong dải $V$, lấy từ Danh mục Sao sáng [@hoffleit1991]. Các sao mờ nhất mà mắt thấy trong bầu trời tối ở gần cấp 6. Các thiên hà mờ nhất của JWST ở gần cấp 31 trên thang AB [@robertson2024].
:::

Từ Mặt Trời đến các thiên hà này là chừng 58 cấp sao, một hệ số chừng $10^{23}$ của thông lượng. Một thang tuyến tính không thể cho thấy một khoảng như thế trên một trang giấy; thang lôgarit của cấp sao thì làm được. Mục tiếp theo hỏi xem một kính thiên văn đi xuống được xa đến đâu trên chiếc thang này.

::: check chk:tel-magnitudes
1. Hai ngôi sao khác nhau 7,5 cấp sao trong cùng một dải. Tỉ số thông lượng của chúng là bao nhiêu?
2. Một ngôi sao cho thông lượng gấp 50 lần một sao khác trong cùng một dải. Tìm hiệu cấp sao của chúng.
3. Một ngôi sao có $m_V = 5{,}0$ và $m_B = 6{,}2$. Nó xanh hơn hay đỏ hơn Vega, sao có $B - V$ gần bằng 0?
4. Thang của Ptolemy bắt đầu ở cấp một. Vì sao Mặt Trời và Sirius có cấp sao âm trên thang hiện đại?
:::
