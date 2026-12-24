---
title: Định luật Hubble
source: content/A1-astronomy/11-galaxies-and-hubble-law/04-hub-hubble-law.md
source_hash: "d20cf800"
translator: agent:m1ch12
reviewed_by: ""
---

Ngày 17 tháng 9 năm 1912, Vesto Slipher ở Đài thiên văn Lowell phơi sáng tấm kính ảnh của tinh vân Andromeda trong 6 giờ 50 phút [@slipher1913]. Quang phổ mờ nhạt cho thấy các vạch tối của vô số ngôi sao, dịch về phía xanh lam. Đến cuối năm, ông có bốn tấm kính ảnh, cho các vận tốc từ 284 đến $\qty{308}{km/s}$. Andromeda tiến về phía ta với vận tốc chừng $\qty{300}{km/s}$, vận tốc lớn nhất trong mọi vật thể đã đo được thời đó. Mục này lần theo vận tốc của các tinh vân từ những tấm kính ảnh của Slipher đến định luật năm 1929 của Hubble. Rồi nó vẽ lại định luật với các khoảng cách ngày nay.

## Các tinh vân của Slipher

Slipher tiếp tục. Đến năm 1917, ông có vận tốc của 25 tinh vân xoắn ốc, và @fig:hub-slipher trình bày chúng [@slipher1917, p. 405]. Bốn tinh vân tiến về phía ta: M31, NGC 221 là thiên hà đồng hành nhỏ của M31, M33 (NGC 598) và M81 (NGC 3031). 21 tinh vân còn lại ra xa, nhanh nhất ở $\qty{1100}{km/s}$. Slipher ước sai số của mỗi vận tốc lên tới $\qty{100}{km/s}$ [@slipher1917, p. 406].

::: figure fig:hub-slipher {fig=a1-11-slipher width=0.8}
Vận tốc xuyên tâm của 25 tinh vân xoắn ốc mà Slipher đo được đến năm 1917 [@slipher1917, p. 405], trong bộ dữ liệu `hubble1929`. Mỗi ô ứng với từng tinh vân, kèm số NGC, xếp chồng trong các khoảng $\qty{200}{km/s}$. Bốn ô trắng tiến về phía ta; 21 ô xám ra xa. Đường đứt nét là vận tốc trung bình, $\qty{502}{km/s}$.
:::

Trung bình của 25 tốc độ, bỏ dấu, là $\qty{573}{km/s}$. Slipher viết 570, chừng ba mươi lần tốc độ trung bình của các sao [@slipher1917, p. 407]. Tính cả dấu, trung bình là $\qty{502}{km/s}$, nên nhìn chung các tinh vân đang ra xa. Slipher hiểu điều này là chuyển động của Ngân Hà xuyên qua các tinh vân, với tốc độ chừng $\qty{700}{km/s}$ [@slipher1917, p. 409]. Ông cũng thấy trong các tốc độ lớn ấy dấu hiệu rằng các tinh vân xoắn ốc là những hệ sao ở rất xa. Điều ông còn thiếu là khoảng cách.

## Bảng của Hubble

Mười hai năm sau, Hubble đã có khoảng cách. Các sao Cepheid của ông ở @sec:hub-cepheids đặt M31 ở xa bên ngoài Ngân Hà. Tháng 1 năm 1929, ông gửi bài báo ngắn tới tạp chí Proceedings of the National Academy of Sciences [@hubble1929]. Bảng 1 của bài cho khoảng cách $r$ và vận tốc $v$ của 24 tinh vân, được vẽ trên @fig:hub-hubble1929 [@hubble1929, p. 169].

Các khoảng cách dựa trên ba loại ngọn nến chuẩn [@hubble1929, pp. 168-169]. Với 6 vật thể gần nhất, Hubble dùng sao Cepheid, sao mới và những sao khác mà ông biết loại. Với 14 tinh vân nữa, ông lấy các sao sáng nhất của mỗi tinh vân, và giả sử rằng chúng đều có cùng cấp sao tuyệt đối, $M = -6{,}3$. Với 4 tinh vân của đám Xử Nữ, ông dùng độ trưng trung bình của các tinh vân trong đám, và đặt đám ở $\qty{2.0}{Mpc}$. Bốn vận tốc là mới, do Milton Humason đo. Mười vận tốc khác lấy từ danh sách năm 1917 của Slipher, đúng đến từng kilômét trên giây.

::: figure fig:hub-hubble1929 {fig=a1-11-hubble1929 width=0.8}
24 tinh vân trong Bảng 1 của Hubble [@hubble1929, p. 169], trong bộ dữ liệu `hubble1929`: vận tốc theo khoảng cách. Đường liền là đường bình phương tối thiểu qua gốc tọa độ, với hệ số góc $\qty{424}{km/(s Mpc)}$. Đường đứt nét là giá trị làm tròn của Hubble, $\qty{500}{km/(s Mpc)}$. Bốn điểm ở $\qty{2.0}{Mpc}$ là đám Xử Nữ.
:::

"Dữ liệu trong bảng cho thấy mối tương quan tuyến tính giữa khoảng cách và vận tốc," Hubble viết [@hubble1929, p. 170]. Các điểm của @fig:hub-hubble1929 tản rộng, nhưng các tinh vân xa hơn ra xa nhanh hơn. Hubble có vận tốc của 46 tinh vân, nhưng chỉ có khoảng cách của 24.

## Hệ số góc của đường thẳng qua gốc tọa độ

Viết định luật dưới dạng $v = H d$, đường thẳng qua gốc tọa độ với hệ số góc $H$. Lấy $n$ thiên hà với khoảng cách $d_i$ và vận tốc $v_i$. Hệ số góc nào khớp với chúng tốt nhất? Hệ số góc tốt nhất làm cho tổng bình phương các phần dư, $S = \sum (v_i - H d_i)^2$, nhỏ nhất có thể. Tại cực tiểu, $\mathrm{d}S/\mathrm{d}H = -2 \sum d_i (v_i - H d_i) = 0$, nên
$$ H = \frac{\sum d_i v_i}{\sum d_i^2} , \qquad \sigma_H = \frac{s}{\sqrt{\sum d_i^2}} , $$ {#eq:hub-slope}
trong đó $s$ là độ tản của các phần dư $v_i - H d_i$, với $n - 1$ trong phép lấy trung bình. Sai số $\sigma_H$ đến từ độ tản của các điểm quanh đường thẳng.

::: example ex:hub-slope-1929 (Hệ số góc của dữ liệu Hubble)
Từ 24 hàng trong Bảng 1 của Hubble, $\sum r_i^2 = \qty{29.518}{Mpc^2}$ và $\sum r_i v_i = \qty{12514}{km.Mpc/s}$. Tìm hệ số góc và sai số.

Theo @eq:hub-slope,
$$ H = \frac{\qty{12514}{km.Mpc/s}}{\qty{29.518}{Mpc^2}} = \qty{423.9}{km/(s Mpc)} . $$
Các phần dư có căn quân phương $\qty{224}{km/s}$, nên $s = \qty{224}{km/s} \times \sqrt{24/23} = \qty{229}{km/s}$. Khi đó
$$ \sigma_H = \frac{\qty{229}{km/s}}{\sqrt{\qty{29.518}{Mpc^2}}} = \qty{42.2}{km/(s Mpc)} . $$
Vậy $H = \qty{424}{km/(s Mpc)} \pm \qty{42}{km/(s Mpc)}$, sai số 10 phần trăm. Các phần dư chạy từ $\qty{-412}{km/s}$ với NGC 3031 đến $\qty{496}{km/s}$ với NGC 1068.
:::

Hubble không khớp đường thẳng đơn giản này. Mặt Trời chuyển động giữa các tinh vân, nên mỗi vận tốc chứa thành phần của chuyển động ấy dọc theo đường ngắm. Hubble khớp đồng thời hệ số góc $K$ và ba thành phần $X$, $Y$, $Z$ của chuyển động Mặt Trời:
$$ v = K r + X \cos\alpha \cos\delta + Y \sin\alpha \cos\delta + Z \sin\delta , $$ {#eq:hub-solar-fit}
với xích kinh $\alpha$ và xích vĩ $\delta$ của mỗi tinh vân. Ông tìm được $K = \qty{465}{km/(s Mpc)} \pm \qty{50}{km/(s Mpc)}$ [@hubble1929, p. 170]. Chương trình `hubblefit` dưới đây lặp lại phép khớp của ông và được $K = \qty{465}{km/(s Mpc)} \pm \qty{56}{km/(s Mpc)}$. Chuyển động Mặt Trời mà chương trình tìm ra có $X = \qty{-69}{km/s}$, $Y = \qty{235}{km/s}$ và $Z = \qty{-200}{km/s}$, so với $-65$, 226 và $-195$ của Hubble. Phép khớp 9 nhóm tinh vân cho ông 513, và ông lấy 500 làm số tròn [@hubble1929, pp. 170-171].

Hai năm trước Hubble, Georges Lemaître đã tìm ra cùng tỉ lệ ấy từ vũ trụ giãn nở trong lí thuyết của Einstein. 42 tinh vân của ông có khoảng cách trung bình $\qty{0.95}{Mpc}$ và vận tốc trung bình $\qty{600}{km/s}$, cho $\qty{625}{km/(s Mpc)}$ [@lemaitre1927; @lemaitre2013, p. 1643]. Bài báo của ông in bằng tiếng Pháp, trên tạp chí của Bỉ, và gần như không ai để ý trong ba năm [@luminet2013].

## Các khoảng cách sai ở đâu

Vận tốc năm 1929 tốt, nhưng khoảng cách thì không. Cosmicflows-4 cho khoảng cách hiện đại của cả 24 vật thể của Hubble [@tully2023], và @fig:hub-hubble-vs-modern so sánh chúng. Mọi khoảng cách của Hubble đều quá ngắn. Với sáu thành viên của Nhóm Địa phương, hệ số chạy từ 1,4 đến 3,2. Với các vật thể còn lại, hệ số chạy từ 3,5 đến 16,7, và trung vị của cả 24 là 7,3. Đám Xử Nữ nằm ở 16,7 đến $\qty{17.7}{Mpc}$, không phải $\qty{2.0}{Mpc}$.

::: figure fig:hub-hubble-vs-modern {fig=a1-11-hubble-vs-modern width=1}
Khoảng cách của Hubble so với khoảng cách ngày nay, trong bộ dữ liệu `cf4-hubble`. (a) Khoảng cách $d$ của từng vật thể trong 24 vật thể theo Cosmicflows-4 [@tully2023], theo khoảng cách $r$ của Hubble [@hubble1929, p. 169], trên các trục lôgarit. Đường đứt nét là $d = r$ và đường liền là $d = 7{,}3\,r$, tỉ số trung vị. (b) Vận tốc của Hubble theo khoảng cách hiện đại. Đường liền là đường khớp qua gốc tọa độ, $\qty{51.1}{km/(s Mpc)}$; đường đứt nét là hệ số góc của định luật ngày nay, $\qty{73.4}{km/(s Mpc)}$.
:::

Vì sao tất cả đều quá ngắn? Hai sai số cùng tác động theo cùng chiều. Ở @sec:hub-cepheids, điểm không của sao Cepheid mờ hơn thực tế hơn cả cấp sao. Và nhiều "sao sáng nhất" trong các tinh vân xa của Hubble là những đám khí phát sáng, sáng hơn các sao sáng nhất chừng 1,8 cấp sao. Năm 1958, Allan Sandage gộp hai sai số lại, được chừng 4,1 cấp sao [@sandage1958, p. 513]. Đó là hệ số $10^{4{,}1/5} = 6{,}6$ về khoảng cách, gần với hệ số trung vị 7,3.

Hình (b) đặt chính các vận tốc của Hubble theo khoảng cách hiện đại. Đường khớp qua gốc tọa độ cho $\qty{51.1}{km/(s Mpc)} \pm \qty{4.0}{km/(s Mpc)}$, và khi tính cả chuyển động Mặt Trời, $K = \qty{53}{km/(s Mpc)} \pm \qty{5}{km/(s Mpc)}$. Hệ số góc của Hubble quá lớn chừng 8 lần, vì các khoảng cách của ông quá ngắn chừng ấy lần. Các điểm tản $\qty{183}{km/s}$ quanh đường thẳng. Trong phạm vi $\qty{18}{Mpc}$, sự giãn nở cho nhiều nhất chừng $\qty{1300}{km/s}$, nên vận tốc riêng của các thiên hà chiếm phần lớn trong mỗi vận tốc. Hubble đã thấy định luật trong dữ liệu chỉ vừa đủ để lộ ra định luật ấy.

## Định luật ngày nay

Ngày nay định luật dựa trên hàng nghìn thiên hà, ở những khoảng cách xa hơn nhiều. @fig:hub-modern-law trình bày 988 thiên hà của Cosmicflows-4 có khoảng cách lấy từ siêu tân tinh loại Ia, đến $\qty{400}{Mpc}$ [@tully2023]. @sec:hub-distance-ladder giải thích các ngôi sao bùng nổ này. Mỗi vận tốc là $c z$, đo so với bức xạ phông vi sóng vũ trụ. Đó là hệ quy chiếu trong đó bức xạ còn lại từ vũ trụ sơ khai trông như nhau theo mọi hướng (Chương 12). Dịch chuyển đỏ $z$ là dịch chuyển đỏ của @eq:spc-redshift, nên $v = c z$ theo @eq:spc-radial-velocity.

::: figure fig:hub-modern-law {fig=a1-11-modern-law width=0.8 interactive=hub-hubble-law}
Định luật Hubble ngày nay: vận tốc $v = c z$ theo khoảng cách của 988 thiên hà có siêu tân tinh loại Ia. Dữ liệu lấy từ Cosmicflows-4 [@tully2023], trong bộ dữ liệu `cf4-hubble`. Các vận tốc được đo so với bức xạ phông vi sóng vũ trụ. Các vạch xám là sai số của khoảng cách, với trung vị 7 phần trăm. Đường thẳng là đường khớp có trọng số qua gốc tọa độ, $v = \qty{73.4}{km/(s Mpc)}\, d$.
:::

::: law law:hub-hubble-law (Định luật Hubble) {evidence=lab:hub-sdss lean="none: a measured law"}
Các thiên hà ở ngoài Nhóm Địa phương ra xa ta với vận tốc tỉ lệ với khoảng cách. Mỗi thiên hà còn chuyển động trong không gian với *vận tốc riêng* của mình. Chuyển động ấy cỡ vài trăm kilômét trên giây, nên định luật đúng theo trung bình. Hằng số tỉ lệ là **hằng số Hubble** $H_0$.
:::

Viết bằng kí hiệu, **định luật Hubble** là
$$ v = H_0\, d , $$ {#eq:hub-hubble-law}
trong đó $v$ là vận tốc lùi xa và $d$ là khoảng cách. Đường khớp có trọng số của @fig:hub-modern-law cho $H_0 = \qty{73.39}{km/(s Mpc)} \pm \qty{0.17}{km/(s Mpc)}$. Đường khớp này cho mỗi thiên hà thêm độ tản $\qty{300}{km/s}$ vì vận tốc riêng, còn đường khớp thường cho 72,88. 771 thiên hà trong phạm vi $\qty{200}{Mpc}$ cho 73,83. Chỉ số dưới 0 nói rằng đây là giá trị ngày nay: Chương 12 cho thấy tốc độ giãn nở thay đổi theo thời gian.

Vậy $H_0$ đã được biết đến 0,2 phần trăm chưa? Chưa: sai số 0,17 chỉ đến từ độ tản của các điểm. Mọi khoảng cách của Cosmicflows-4 dựa trên cùng điểm không, từ sao Cepheid và đỉnh nhánh sao khổng lồ đỏ. Điểm không ấy bất định chừng 4 phần trăm, và nó dời mọi khoảng cách, do đó cả $H_0$, cùng lúc. Chính Cosmicflows-4 cho $H_0 = \qty{74.6}{km/(s Mpc)} \pm \qty{0.8}{km/(s Mpc)}$, với sai số hệ thống có thể cỡ 3 [@tully2023]. @sec:hub-distance-ladder lần theo điểm không xuống dọc chiếc thang.

Định luật cũng cong đi ở khoảng cách lớn. Ở $\qty{400}{Mpc}$, dịch chuyển đỏ gần 0,1, và $c z$ không còn là vận tốc đơn thuần của @eq:hub-hubble-law. Hiệu chỉnh bậc nhất cho vũ trụ giãn nở nâng đường khớp lên 75,77. Chương 12 trở lại vấn đề này.

::: example ex:hub-100mpc (Thiên hà ở 100 Mpc)
Lấy $H_0 = \qty{70}{km/(s Mpc)}$. Thiên hà ở $\qty{100}{Mpc}$ ra xa nhanh đến đâu? Vạch H-alpha của thiên hà, ở $\qty{656.28}{nm}$ khi đứng yên, xuất hiện ở đâu?

Theo @eq:hub-hubble-law,
$$ v = \qty{70}{km/(s Mpc)} \times \qty{100}{Mpc} = \qty{7000}{km/s} . $$
Khi đó $z = v/c = 7000/299\,792 = 0{,}0233$, và theo @eq:spc-redshift vạch xuất hiện ở
$$ \lambda = (1 + z)\,\lambda_0 = 1.0233 \times \qty{656.28}{nm} = \qty{671.6}{nm} . $$
Vạch dịch xa hơn về phía đỏ. Vận tốc riêng $\qty{300}{km/s}$ bằng 4 phần trăm của $\qty{7000}{km/s}$, nên khoảng cách suy từ vận tốc chính xác đến chừng 4 phần trăm.
:::

::: example ex:hub-halpha (Khoảng cách từ H-alpha)
Vạch H-alpha của thiên hà xuất hiện ở $\qty{689.1}{nm}$. Tìm dịch chuyển đỏ, vận tốc và khoảng cách của thiên hà, với $H_0 = \qty{70}{km/(s Mpc)}$.

Theo @eq:spc-redshift,
$$ z = \frac{\qty{689.1}{nm}}{\qty{656.28}{nm}} - 1 = 0.0500 . $$
Vận tốc là $v = c z = \qty{14990}{km/s}$, và theo @eq:hub-hubble-law
$$ d = \frac{v}{H_0} = \frac{\qty{14990}{km/s}}{\qty{70}{km/(s Mpc)}} = \qty{214}{Mpc} . $$
Thiên hà ở cách chừng 700 triệu năm ánh sáng. Chỉ từ quang phổ, ta đã có khoảng cách mà không cần ngọn nến chuẩn nào, khi đã biết $H_0$.
:::

## Thời gian Hubble

Hằng số Hubble là tốc độ chia cho khoảng cách, nên có đơn vị là nghịch đảo của thời gian. Nghịch đảo của hằng số là **thời gian Hubble**,
$$ t_H = \frac{1}{H_0} . $$ {#eq:hub-hubble-time}
Thời gian này có ý nghĩa đơn giản. Giả sử mọi thiên hà giữ nguyên tốc độ. Khi đó thiên hà ở khoảng cách $d$ với tốc độ $v = H_0 d$ đã rời chỗ của ta cách đây khoảng thời gian $d/v = 1/H_0$. Thời gian ấy như nhau với mọi thiên hà: tất cả chúng đã ở cùng chỗ cách đây $t_H$.

::: example ex:hub-hubble-time (Thời gian Hubble với 70 và với 500)
Tìm $t_H$ với $H_0 = \qty{70}{km/(s Mpc)}$ và với $\qty{500}{km/(s Mpc)}$ của Hubble. So sánh mỗi giá trị với tuổi Trái Đất, $\qty{4.54e9}{yr}$ [@dalrymple2001]. 1 megaparsec bằng $\qty{3.0857e19}{km}$.

Với 70,
$$ t_H = \frac{\qty{3.0857e19}{km}}{\qty{70}{km/s}} = \qty{4.408e17}{s} = \qty{1.397e10}{yr} , $$
chừng 14,0 tỉ năm, gấp ba tuổi Trái Đất. Với 500, thời gian ngắn hơn 7,14 lần, $\qty{1.956e9}{yr}$. Đó là 0,43 tuổi Trái Đất. Hằng số của Hubble làm vũ trụ trẻ hơn đá của Trái Đất. Giá trị năm 1958 của Sandage cho thời gian Hubble gần 13 tỉ năm, và câu đố biến mất [@sandage1958, p. 513].
:::

## Mọi thiên hà thấy cùng định luật

Nếu mọi thiên hà đều ra xa ta, phải chăng ta ở tâm? Hãy nghĩ tới ổ bánh mì nho khô đang nở trong lò, @fig:hub-raisin. Trong 1 giờ, mọi độ dài trong khối bột tăng thêm phân nửa. Lúc đầu, nhìn từ hạt nho A, hạt cách 1 cm ra xa với tốc độ $\qty{0.5}{cm/h}$, và hạt cách 4 cm với tốc độ $\qty{2}{cm/h}$. Tốc độ tỉ lệ với khoảng cách, với $H = \qty{0.5}{h^-1}$. Nhìn từ hạt C, ở giữa, các hạt nho ra xa theo cùng định luật.

::: figure fig:hub-raisin {fig=a1-11-raisin width=0.8 interactive=hub-raisin}
Bánh mì nho khô làm mô hình của định luật Hubble. (a) Năm hạt nho khô, cách nhau 1 cm. (b) Sau 1 giờ, mọi độ dài đã tăng thêm phân nửa. Nhìn từ A, các mũi tên cho tốc độ của các hạt khác theo cm mỗi giờ: chúng tăng tỉ lệ với khoảng cách. (c) Cùng ổ bánh nhìn từ C: định luật vẫn như thế. Không hạt nho nào ở tâm của sự giãn nở.
:::

Đại số cũng nói như vậy. Giả sử ta thấy mỗi thiên hà $i$ ở vị trí $\vec r_i$ với vận tốc $\vec v_i = H_0 \vec r_i$. Người quan sát trên thiên hà B thấy thiên hà $i$ ở $\vec r_i - \vec r_B$, với vận tốc
$$ \vec v_i - \vec v_B = H_0\, (\vec r_i - \vec r_B) . $$
Đây lại là định luật Hubble, với cùng $H_0$. Mọi thiên hà đều thấy tất cả các thiên hà khác ra xa, và không thiên hà nào là tâm. Bản thân các hạt nho không lớn lên; chỉ có khối bột giữa chúng nở ra. Tương tự, các thiên hà và các sao trong chúng được hấp dẫn giữ lại với nhau, và không giãn nở.

::: simulation sim:hub-hubblefit (Khớp định luật Hubble) {sim=hubblefit}
Chương trình `sims/A1/hubblefit` khớp $v = H d$ qua gốc tọa độ, theo @eq:hub-slope và bằng phép khớp có trọng số. Trọng số gồm sai số của vận tốc, độ tản $\qty{300}{km/s}$ cho vận tốc riêng và sai số của khoảng cách. Chương trình khớp bốn bộ: 24 vật thể của Hubble, cũng các vật thể ấy với khoảng cách hiện đại, 988 thiên hà có siêu tân tinh và 11 thiên hà của @sec:hub-sdss-lab. Các bộ dữ liệu là `hubble1929`, `cf4-hubble` và `sdss-galaxies`. Chương trình lặp lại phép khớp @eq:hub-solar-fit của Hubble cùng với chuyển động Mặt Trời. Các phép kiểm thử kiểm tra thời gian Hubble và hệ số góc của các điểm tạo bằng tay. Các thiên hà tổng hợp tạo với $H = 70$ cho lại 70 trong phạm vi sai số, và qua 300 bộ như thế các sai số có độ lớn đúng. Mọi hệ số góc của mục này đều lấy từ kết quả của chương trình. Với `-in`, chương trình khớp bảng của riêng bạn.
:::

::: check chk:hub-hubble-law
1. Thiên hà ở $\qty{50}{Mpc}$. @eq:hub-hubble-law cho vận tốc bao nhiêu với $H_0 = \qty{70}{km/(s Mpc)}$?
2. Vì sao Hubble khớp chuyển động Mặt Trời đồng thời với hệ số góc $K$?
3. Các khoảng cách của Hubble quá ngắn chừng 7 lần. Điều đó đã làm gì với $H_0$ của ông, và với thời gian Hubble của ông?
4. Trong ổ bánh của @fig:hub-raisin, hạt nho cách bạn 3 cm ra xa với tốc độ $\qty{1.5}{cm/h}$. Hạt cách 5 cm ra xa nhanh đến đâu?
5. Vì sao sai số $\qty{0.17}{km/(s Mpc)}$ trong đường khớp của @fig:hub-modern-law không phải là độ bất định thật của $H_0$?
:::
