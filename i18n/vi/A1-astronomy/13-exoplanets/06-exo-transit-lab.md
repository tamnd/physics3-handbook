---
title: "Thực hành: một lần đi qua trên bàn và trong dữ liệu TESS"
source: content/A1-astronomy/13-exoplanets/06-exo-transit-lab.md
source_hash: b6dc7105
translator: agent:m1ch08
reviewed_by: ""
---

@sec:exo-transits nói rằng độ sâu của một lần đi qua là tỉ số của hai diện tích. Một quy tắc đọc trong sách có giá trị kém hơn một quy tắc tận mắt thấy trên bàn. Bài thực hành này trước hết tạo một lần đi qua bằng một ngọn đèn và một quả bóng, và kiểm tra quy tắc bằng điện thoại. Sau đó nó lấy đường cong ánh sáng của một ngôi sao thật từ TESS, và tìm kích thước hành tinh của ngôi sao ấy cùng với sai số.

## Một ngôi sao trên bàn

Nhìn từ cảm biến ánh sáng của điện thoại, một ngọn đèn là một đĩa nhỏ sáng. Một quả bóng đi qua giữa hai thứ ấy che một phần đĩa, như một hành tinh che một phần ngôi sao của nó. Điều quan trọng là kích thước của mỗi vật nhìn từ cảm biến, tức kích thước góc của nó. Một bóng đèn đường kính $D$ ở độ cao $H$ trên cảm biến trải ra góc $D/H$. Một quả bóng đường kính $d$ ở độ cao $h$ trải ra góc $d/h$. Nếu quả bóng trông nhỏ hơn bóng đèn, ánh sáng giảm theo tỉ số của hai diện tích, như ở @eq:exo-depth:
$$ \delta = \left( \frac{d/h}{D/H} \right)^2 = \left( \frac{d\,H}{D\,h} \right)^2 . $$ {#eq:exo-lab-desk}
Quả bóng phải treo gần bóng đèn, nơi nó trông nhỏ. Ở gần cảm biến, nó trông lớn hơn bóng đèn và che hết bóng đèn, như Mặt Trăng trong một lần nhật thực.

@fig:exo-lab-desk cho thấy cách bố trí. Cảm biến ánh sáng của điện thoại nằm gần camera ở phía trên màn hình. Ứng dụng miễn phí phyphox đọc nó theo lux, nhiều lần mỗi giây. Cảm biến cũng thu ánh sáng của căn phòng, từ tường, trần và cửa sổ. Hãy đo ánh sáng ấy khi tắt đèn và trừ nó khỏi mọi số đọc.

::: figure fig:exo-lab-desk {fig=a1-13-lab-desk width=0.8}
Lần đi qua trên bàn. Một quả bóng treo trên sợi chỉ đung đưa dưới một bóng đèn LED mờ, và một chiếc điện thoại nằm phẳng bên dưới, cảm biến ánh sáng của nó ở ngay dưới bóng đèn. Các góc $D/H$ của bóng đèn và $d/h$ của quả bóng được nhìn từ cảm biến. Không theo tỉ lệ.
:::

::: lab lab:exo-desk-transit (Một lần đi qua trên bàn của bạn) {kind=home kit=phone}
*Mục tiêu.* Tạo một lần đi qua bằng một ngọn đèn và một quả bóng, đo độ sâu của nó bằng cảm biến ánh sáng của điện thoại, và so sánh với tỉ số các diện tích, @eq:exo-lab-desk.

*Dụng cụ.* Một đèn bàn có bóng LED mờ, tròn và rộng khoảng $\qty{9.5}{cm}$ (loại bóng cầu to). Ba quả bóng cỡ 3 đến $\qty{6}{cm}$, chẳng hạn một quả bóng bàn, một quả bóng golf và một quả bóng cao su nhỏ. Với bóng đèn nhỏ hơn, chỉ dùng những quả bóng hẹp hơn hai phần ba bóng đèn, nếu không quả bóng có thể che hết bóng đèn. Chỉ, băng dính, một cây thước hoặc thước dây, và một điện thoại có ứng dụng phyphox.

*Chuẩn bị.* Làm việc trong một căn phòng có thể làm tối. Kẹp hoặc chặn ngọn đèn sao cho bóng đèn hướng thẳng xuống, cách mặt bàn khoảng $\qty{60}{cm}$. Tìm cảm biến ánh sáng của điện thoại. Mở công cụ "Light" của phyphox, rồi lấy ngón tay che từng phần điện thoại cho đến khi số đọc giảm. Đặt điện thoại nằm phẳng với cảm biến ở ngay dưới giữa bóng đèn. Dán một quả bóng vào giữa một sợi chỉ dài. Dán hai đầu sợi chỉ vào đèn ở phía trên bóng đèn, mỗi đầu ở một bên. Khi đó quả bóng treo ở đáy chữ V, tâm của nó thấp hơn tâm bóng đèn khoảng $\qty{10}{cm}$, và nó chỉ đung đưa dọc theo một đường.

*Các phép đo.*

1. Đo $D$, đường kính phần phát sáng của bóng đèn, và $H$, từ bóng đèn đến cảm biến. Đo $d$ của mỗi quả bóng, và $h$, từ giữa quả bóng đến cảm biến.
2. Tắt đèn và đọc ánh sáng của căn phòng, $E_0$, trong 10 giây.
3. Bật đèn và chờ hai phút cho nó ổn định. Bắt đầu ghi.
4. Đẩy nhẹ quả bóng cho nó đung đưa, sao cho mỗi lần đung đưa nó đi qua giữa bóng đèn và cảm biến một lần. Ghi 10 lần đung đưa.
5. Lặp lại với hai quả bóng kia, ở cùng $h$.

*Phân tích.*

1. Trừ $E_0$ khỏi mọi số đọc. Tìm mức $E_1$ giữa các lần sụt và mức thấp nhất $E_2$ trong mỗi lần sụt, rồi lấy trung bình của 10 lần sụt.
2. Độ sâu là $\delta = (E_1 - E_2)/E_1$. Sai số của nó là độ lệch chuẩn của 10 lần sụt chia cho $\sqrt{10}$.
3. Tính $(d\,H/(D\,h))^2$ cho mỗi quả bóng, và vẽ độ sâu đo được theo nó. Các điểm phải nằm trên một đường thẳng qua gốc tọa độ.
4. Khớp hệ số góc. Hệ số góc nhỏ hơn 1 nghĩa là một phần ánh sáng đến cảm biến theo một đường khác.

*Một bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải số đo. Một bóng đèn có $D = \qty{9.5}{cm}$ treo ở $H = \qty{60.0}{cm}$, nên nó trải ra $\qty{0.158}{rad}$. Các quả bóng treo ở $h = \qty{50.0}{cm}$. Sáu phần trăm ánh sáng tại cảm biến đến từ tường và trần, và quả bóng không che được phần ấy. Căn phòng cho $E_0 = \qty{12}{lx}$ khi tắt đèn.

| Quả bóng | $d$ (cm) | $(d\,H/(D\,h))^2$ | $E_1$ (lx) | $E_2$ (lx) | $\delta$ |
| --- | --- | --- | --- | --- | --- |
| Bóng bàn | 4,0 | 0,255 | 853 | 649 | 0,239 |
| Golf | 4,3 | 0,295 | 852 | 616 | 0,277 |
| Cao su | 6,0 | 0,574 | 854 | 392 | 0,541 |

Mỗi độ sâu có sai số khoảng 0,006. Một đường thẳng qua gốc tọa độ khớp với ba điểm với hệ số góc $0.94 \pm 0.01$. Độ sâu theo đúng tỉ số các diện tích, trừ đi 6 phần trăm ánh sáng mà quả bóng không thể che. @fig:exo-lab-depths cho thấy các điểm và đường thẳng.

::: figure fig:exo-lab-depths {fig=a1-13-lab-depths width=1}
Bản ghi mô phỏng, không phải số đo. Bên trái: ánh sáng tại cảm biến với ba quả bóng, mỗi quả mười lần đung đưa. Bên phải: độ sâu của các lần sụt theo tỉ số các diện tích, $(d\,H/(D\,h))^2$, với đường khớp có hệ số góc 0,94 và đường có hệ số góc 1.
:::

*Bản ghi của bạn.* Lập cùng một bảng với ngọn đèn và các quả bóng của bạn. Ghi độ sâu của mỗi quả bóng cùng sai số, hệ số góc của đường thẳng, và phần ánh sáng mà quả bóng không che được.

*Những gì phương pháp không làm được.* Một bóng đèn mờ không sáng đều khắp nơi, nên rìa của nó giống như rìa của một ngôi sao. Quả bóng được chiếu từ trên xuống và đổ một bóng mờ, và một phần ánh sáng của chính nó đến được cảm biến. Các độ sâu lớn hơn hàng chục lần so với một Sao Mộc nóng, vì một quả bóng vài xentimét không nhỏ so với một bóng đèn. Một cuộc tìm kiếm thật cần độ chính xác vài phần mười nghìn, mức mà điện thoại không đạt được.

::: safety
Dùng bóng đèn LED, loại luôn mát. Không chạm vào bóng đèn halogen hay bóng đèn sợi đốt, loại nóng đến mức gây bỏng, và không treo bóng gần loại đèn ấy. Bảo đảm ngọn đèn đứng vững và không thể đổ lên bàn hay lên điện thoại. Để dây điện tránh xa chỗ làm việc, và tắt đèn trước khi di chuyển nó.
:::
:::

## Một ngôi sao trong dữ liệu TESS

Phần thứ hai dùng đường cong ánh sáng mở đầu chương này: ngôi sao HD 209458, do TESS ghi trong dải thứ 56 của nó, vào tháng 9 năm 2022. Cuốn sách giữ dữ liệu trong `data/A1/tess-hot-jupiter/`, ở tệp `extract/hd209458-s56.csv`. Mỗi dòng chứa thời gian theo ngày, thông lượng đã được nhóm TESS hiệu chỉnh, sai số của nó, và một cờ đánh dấu dữ liệu xấu. Các thời điểm cách nhau 2 phút, trong 28 ngày.

Một đường cong ánh sáng có nhiễu, và không lần sụt nào hoàn hảo. Hai bước giúp tận dụng tối đa bản ghi. Thứ nhất, gập đường cong ánh sáng. Mỗi thời điểm $t$ ứng với pha của nó, tức thời gian kể từ điểm giữa của lần đi qua gần nhất trước đó, $(t - T_0) \bmod P$. Khi đó mọi lần sụt chồng lên nhau, và trung bình của chúng ít nhiễu hơn hẳn bất kì lần sụt nào. Thứ hai, khớp một mô hình. Chương trình `transit` của cuốn sách tính đường cong ánh sáng của một hành tinh trước một đĩa tối dần về phía rìa. Trên đĩa, $I/I_\mathrm{c} = 1 - u\,(1 - \cos\theta)$. Với $u = 0.6$ đây là @eq:str-limb. Ánh sáng đỏ của TESS ít bị tối rìa hơn, nên $u$ được để tự do. Phép khớp tìm $k = R_\mathrm{p}/R_\star$, $b$, $a/R_\star$ và $u$, theo @eq:exo-duration và diện tích mà hành tinh che.

::: lab lab:exo-tess-transit (Bán kính của một hành tinh từ TESS) {kind=data data=tess-hot-jupiter}
*Mục tiêu.* Tìm chu kì, độ sâu và bán kính của hành tinh HD 209458 b, cùng các sai số, và khối lượng riêng của ngôi sao của nó.

*Dụng cụ.* Một máy tính có bảng tính hoặc Python, và chương trình `transit` của cuốn sách.

*Các bước.*

1. Giữ các dòng có cờ 0. Chia thông lượng cho trung vị của nó, và vẽ nó theo thời gian. Đếm các lần sụt.
2. Đọc thời điểm giữa của mỗi lần sụt. Khớp một đường thẳng cho các thời điểm theo số thứ tự $n$ của mỗi lần sụt, $t_n = T_0 + nP$. Hệ số góc là chu kì.
3. Gập đường cong ánh sáng với $P$ và $T_0$. Lấy trung bình theo các khoảng 5 phút, rồi đọc độ sâu ở giữa lần sụt và thời gian từ tiếp xúc thứ nhất đến tiếp xúc thứ tư.
4. Tìm $k = \sqrt{\delta}$ từ độ sâu, như thể đĩa sáng đều.
5. Khớp mô hình của `transit` với đường cong đã gập, và so sánh $k$ của nó với $k$ ở bước 4. Xem các phần dư, tức dữ liệu trừ đi mô hình.
6. Tìm $R_\mathrm{p}$ từ $k$ và $R_\star = 1.155\,R_\odot$, có sai số 1,3 phần trăm [@torres2008]. Tìm $\rho_\star$ từ $a/R_\star$ theo @eq:exo-star-density.

*Một phân tích mẫu.* Bản ghi có 18 791 điểm tốt và tám lần sụt. Thời điểm của tám điểm giữa khớp một đường thẳng với $P = \qty{3.52473}{d}$, có sai số $\qty{0.00001}{d}$, tức khoảng 1 giây. Mỗi điểm giữa nằm cách đường thẳng không quá 0,14 phút. Đường cong đã gập có đáy tròn. Ở giữa, ánh sáng giảm 1,61 phần trăm, và lần sụt kéo dài khoảng 3,1 giờ. Khi đó bước 4 cho $k = \sqrt{0.0161} = 0.127$.

Phép khớp của `transit` cho $k = 0.1219$, $b = 0.53$, $a/R_\star = 8.70$ và $u = 0.42$. $\chi^2$ của nó là 200 với 199 bậc tự do, nên mô hình chỉ để lại nhiễu. Một đĩa sáng đều, với $u = 0$, khớp kém hơn nhiều: $\chi^2$ của nó là 1606. Đĩa tối rìa làm giữa lần sụt sâu hơn $k^2$, nên bước 4 cho $k$ cao hơn 4 phần trăm. @fig:exo-lab-fold cho thấy đường cong đã gập, phép khớp và các phần dư.

Một phép khớp cẩn thận nhiều đường cong ánh sáng của @torres2008 cho $k = 0.12086$, $b = 0.507$ và $a/R_\star = 8.76$. $k$ tìm được ở đây lớn hơn 0,9 phần trăm, $b$ lớn hơn 0,03, và $a/R_\star$ nhỏ hơn 0,6 phần trăm. Sai số 0,0002 của $k$ có được khi khớp lại $b$, $a/R_\star$ và $u$ ở mỗi giá trị $k$. Vậy khoảng chênh gấp chừng sáu lần sai số ấy. Hai phép khớp nữa của `transit` cho thấy nó đến từ đâu. Khi giữ $b$ và $a/R_\star$ ở các giá trị của Torres, luật tuyến tính cho $k = 0.1209$, nhưng $\chi^2$ của nó tăng thêm 103. Một luật bậc hai, $1 - u_1 (1 - \cos\theta) - u_2 (1 - \cos\theta)^2$, khớp tốt hơn một chút, với $k = 0.1214$. Khi giữ các giá trị của Torres, nó cho $k = 0.1204$, và $\chi^2$ của nó chỉ tăng 8,5. Vậy luật tối rìa làm $k$ dịch đi nhiều hơn nhiễu, và một dải dữ liệu không tự xác định được $b$ và $a/R_\star$.

Bán kính của hành tinh là
$$ R_\mathrm{p} = k R_\star = 0.1219 \times 1.155 \times \qty{6.957e8}{m} = \qty{9.80e7}{m} , $$
tức 1,37 lần bán kính Sao Mộc. Sai số của $k$ do nhiễu khoảng 0,15 phần trăm, và việc chọn luật thêm khoảng 0,5 phần trăm. Cả hai đều nhỏ hơn 1,3 phần trăm của $R_\star$. Gộp lại, chúng cho $R_\mathrm{p} = (1.37 \pm 0.02)\,R_\mathrm{J}$. Theo @eq:exo-star-density, ngôi sao có $\rho_\star = \qty{1000}{kg/m^3}$.

::: figure fig:exo-lab-fold {fig=a1-13-lab-fold width=1 interactive=exo-transit}
Trên: đường cong ánh sáng TESS của HD 209458 gập theo chu kì 3,52473 ngày, lấy trung bình theo các khoảng 5 phút, với phép khớp của một đĩa tối rìa (nét liền) và đĩa sáng đều khớp tốt nhất (nét đứt). Dưới: các phần dư của phép khớp tối rìa, tính theo phần triệu. Dữ liệu: TESS, dải 56, từ MAST [@ricker2015].
:::

*Bản ghi của bạn.* Ghi chu kì của bạn cùng sai số, và độ sâu. Ghi $k$ từ độ sâu và từ phép khớp, bán kính của hành tinh cùng sai số, và khối lượng riêng của ngôi sao.

*Những gì phương pháp không làm được.* Lần đi qua chỉ cho bán kính của hành tinh theo đơn vị bán kính của ngôi sao. Kích thước của ngôi sao phải lấy từ nguồn khác, ở đây từ quang phổ và khoảng cách của nó. Sai số của nó truyền sang bán kính của hành tinh. Khối lượng của hành tinh phải lấy từ sự lắc lư. Với khối lượng 0,69 lần Sao Mộc của @torres2008, bán kính tìm được ở đây cho HD 209458 b khối lượng riêng $\qty{330}{kg/m^3}$, gần với giá trị ở @sec:exo-transits. 28 ngày của một dải chỉ bắt được các hành tinh có chu kì ngắn hơn khoảng hai tuần. TESS chỉ quay lại cùng một vùng trời sau một hoặc hai năm.
:::
