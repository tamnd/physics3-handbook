---
title: Một quá khứ nóng
source: content/A1-astronomy/12-big-bang/03-bbg-hot-past.md
source_hash: 8da394c7
translator: agent:m1ch08
reviewed_by: ""
---

Nếu vũ trụ lớn lên, thì trong quá khứ nó nhỏ hơn, và một chất khí bị nén sẽ nóng lên. Ánh sáng cũng vậy. Mục này theo ánh sáng của vũ trụ ngược về quá khứ, khi hệ số tỉ lệ co lại. Nó tìm thấy một quá khứ nóng đến mức nguyên tử không thể tồn tại, và một thời điểm khi vũ trụ trở nên trong suốt.

## Bức xạ trong một chiếc hộp lớn dần

Hãy hình dung một chiếc hộp có thành là gương, chứa đầy bức xạ vật đen, như ở @fig:bbg-box. Cho chiếc hộp lớn lên cùng vũ trụ, sao cho mỗi cạnh tỉ lệ với $a$. Mọi sóng trong hộp đều bị kéo giãn như ở @eq:bbg-redshift, nên mọi bước sóng tăng theo $a$, và đỉnh của phổ cũng vậy. Theo định luật Wien, @eq:spc-wien, bước sóng đỉnh là $b/T$. Vậy nhiệt độ giảm khi chiếc hộp lớn lên:
$$ T = \frac{T_0}{a} = T_0\, (1 + z) , $$ {#eq:bbg-temperature}
với $T_0$ là nhiệt độ ngày nay, ở $a = 1$.

::: figure fig:bbg-box {fig=a1-12-box width=0.8}
Bức xạ nhiệt trong một hộp đang giãn nở. Khi mọi bước sóng tăng gấp đôi, phổ ở $\qty{3000}{K}$ trở thành phổ ở $\qty{1500}{K}$. Nó có cùng hình dạng, dịch sang phải và thấp hơn 16 lần.
:::

Nhưng ánh sáng trong chiếc hộp đã lớn có còn là bức xạ vật đen không? Hãy đếm các photon: chiếc hộp giữ mọi photon của nó trong khi thể tích tăng theo $a^3$, nên số photon trong mỗi mét khối giảm theo $1/a^3$. Mỗi photon có năng lượng $hc/\lambda$ (@eq:spc-photon-energy), giảm theo $1/a$. Khi đó năng lượng trong mỗi mét khối giảm theo $1/a^4$. Một vật đen chứa năng lượng $4\sigma T^4/c$ trong mỗi mét khối, và với $T \propto 1/a$ năng lượng đó cũng giảm theo $1/a^4$. Hai điều khớp nhau trong từng dải bước sóng, không chỉ trong tổng. Vậy phổ bị kéo giãn lại là một đường cong Planck, ở nhiệt độ thấp hơn $T_0/a$, giữ nguyên hình dạng và trượt về phía sóng dài.

## Vật chất và bức xạ

Vũ trụ chứa vật chất cũng như ánh sáng. Vật chất gồm những hạt mà năng lượng chủ yếu là khối lượng của chúng, $mc^2$, và năng lượng ấy không đổi khi chiếc hộp lớn lên. Vậy khối lượng riêng của vật chất giảm theo $1/a^3$. Khối lượng riêng của bức xạ giảm nhanh hơn, theo $1/a^4$, vì mỗi photon còn mất năng lượng. Như vậy, đi ngược thời gian, bức xạ lấn dần vật chất. Lấy tỉ số của hai khối lượng riêng, với chỉ số 0 cho ngày nay:
$$ \frac{\rho_\mathrm{r}}{\rho_\mathrm{m}} = \frac{\rho_\mathrm{r,0}}{\rho_\mathrm{m,0}} \cdot \frac{1}{a} . $$ {#eq:bbg-density-ratio}
Ở đây $\rho_\mathrm{r}$ là mật độ năng lượng của bức xạ chia cho $c^2$, để nó có đơn vị của khối lượng riêng.

Ngày nay bức xạ chỉ chiếm một phần nhỏ. Các photon của bức xạ phông vi sóng, cùng với các neutrino, cộng lại bằng khoảng 1/3500 khối lượng riêng của vật chất [@planck2020]. Theo @eq:bbg-density-ratio hai đại lượng bằng nhau khi $a$ vào khoảng 1/3500, ở $z \approx 3400$, và trước đó bức xạ thống trị vũ trụ. @fig:bbg-density-a cho thấy cả hai khối lượng riêng theo $a$, trên các trục logarit, nơi mỗi lũy thừa của $a$ trở thành một đường thẳng.

::: figure fig:bbg-density-a {fig=a1-12-density-a width=0.8}
Khối lượng riêng của bức xạ, vật chất và năng lượng tối theo hệ số tỉ lệ $a$. Bức xạ giảm theo $a^{-4}$ và vật chất theo $a^{-3}$, nên hai bên bằng nhau ở $a \approx 3 \times 10^{-4}$, tức $z \approx 3400$. Năng lượng tối chiếm ưu thế ngay trước ngày nay.
:::

## Nhiệt độ và thời gian

@eq:bbg-temperature biến hệ số tỉ lệ thành một nhiệt độ, và mô hình của @fig:bbg-scale-factor biến nó thành một thời điểm. @fig:bbg-temp-time cho thấy kết quả. Một giây sau lúc khởi đầu, nhiệt độ vào khoảng $\qty{1e10}{K}$. Không hạt nhân nào giữ được liên kết, và vũ trụ là một nồi súp gồm proton, neutron, electron, photon và neutrino. Sau vài phút nó đã nguội đến khoảng $\qty{1e9}{K}$, và những hạt nhân đầu tiên hình thành. Ở phần sau của chương ta sẽ theo dõi vài phút đầu ấy, nhưng ở đây ta nhảy tới sự kiện lớn tiếp theo, khi các nguyên tử hình thành.

::: figure fig:bbg-temp-time {fig=a1-12-temp-time width=1}
Nhiệt độ của bức xạ theo thời gian kể từ Vụ Nổ Lớn, theo mô hình của chương này [@planck2020]. Thời điểm của các sao đầu tiên là một ước lượng làm tròn.
:::

::: example ex:bbg-z1100 (Nhiệt độ ở dịch chuyển đỏ 1100)
Bức xạ phông vi sóng ngày nay có $T_0 = \qty{2.7255}{K}$ [@fixsen2009]. Nhiệt độ của nó ở $z = 1100$ là bao nhiêu, và đỉnh phổ của nó khi đó nằm ở đâu?

Theo @eq:bbg-temperature,
$$ T = T_0\, (1 + z) = \qty{2.7255}{K} \times 1101 = \qty{3001}{K} . $$
Theo định luật Wien, đỉnh phổ khi đó ở
$$ \lambda_\mathrm{max} = \frac{b}{T} = \frac{\qty{2.898e-3}{m.K}}{\qty{3001}{K}} = \qty{966}{nm} , $$
trong vùng hồng ngoại gần. Khi đó vũ trụ phát sáng như dây tóc của một ngọn đèn mờ, với một chút ánh sáng đỏ ở đầu sóng ngắn của phổ.
:::

## Vũ trụ trở nên trong suốt

Một nguyên tử hiđrô giữ electron của nó với năng lượng $\qty{13.6}{eV}$, và một photon có năng lượng lớn hơn thế có thể giật electron ra. Ở nhiệt độ cao các photon làm điều này liên tục, và chất khí là một plasma gồm các proton và electron tự do. Các electron tự do tán xạ ánh sáng mạnh. Một photon trong plasma chỉ đi được một quãng ngắn trước khi bật ra khỏi một electron, nên vũ trụ không trong suốt, như một màn sương dày.

Khi nào các nguyên tử giữ được electron của chúng? Một phỏng đoán đầu tiên đặt $k_\mathrm{B} T$ bằng $\qty{13.6}{eV}$, cho $T = \qty{158000}{K}$. Phỏng đoán đó cao quá nhiều, vì vũ trụ chứa khoảng 1,6 tỉ photon cho mỗi nguyên tử. Photon điển hình có thể có năng lượng quá nhỏ. Thế nhưng số ít photon ở đuôi nóng của đường cong Planck vẫn phá vỡ được mỗi nguyên tử mới. Chúng giữ phần lớn chất khí ở trạng thái ion hóa cho đến khi nó nguội xuống khoảng $\qty{3000}{K}$. @fig:bbg-recombination cho thấy tỉ lệ electron tự do giảm khi chất khí nguội đi.

::: figure fig:bbg-recombination {fig=a1-12-recombination width=0.8}
Tỉ lệ hiđrô bị ion hóa, theo phương trình Saha. Một nửa lượng hiđrô bị ion hóa ở $\qty{3760}{K}$. Đến $\qty{3000}{K}$, ở $z \approx 1100$, gần như không còn, và ánh sáng đi tự do.
:::

Sự kết hợp của electron và proton thành nguyên tử được gọi là **tái hợp**. Cái tên thật lạ, vì trước đó chúng chưa từng kết hợp. Sự tái hợp xảy ra ở $z \approx 1090$, khoảng 370 000 năm sau lúc khởi đầu [@planck2020]. Khi các electron đã bị liên kết trong nguyên tử, các photon ngừng tán xạ, vì hiđrô trung hòa để ánh sáng của một vật 3000 K đi qua. Màn sương tan, và từ đó phần lớn các photon ấy đã bay tiếp theo đường thẳng qua một vũ trụ trong suốt.

## Bề mặt tán xạ cuối cùng

Hãy đứng trong một màn sương đang tan, và nhìn quanh. Ở gần không khí đã trong, nhưng ở xa bạn vẫn thấy bức tường sương, ở nơi ánh sáng đến với bạn bị tán xạ lần cuối. Vũ trụ sơ khai cho cùng một cảnh, vì nhìn ra xa theo một hướng bất kì cũng là nhìn ngược về quá khứ. Đủ xa, bạn thấy chất khí ở lúc nó trở nên trong suốt, ở $z \approx 1090$. Sau điểm đó vũ trụ không trong suốt, và không có ánh sáng nào từ xa hơn về trước đến được với ta.

Nơi đó tạo thành một mặt cầu quanh ta, bề mặt tán xạ cuối cùng (@fig:bbg-last-scattering). Ánh sáng của nó rời đi cách đây khoảng 13,8 tỉ năm, từ chất khí khi đó cách ta khoảng 41 triệu năm ánh sáng. Ngày nay chất khí ấy cách ta khoảng $\qty{45e9}{ly}$, gần rìa của vũ trụ quan sát được. Một người quan sát ở thiên hà khác thấy mặt cầu của riêng mình, làm từ chất khí khác. Bề mặt này là một nơi trong thời gian cũng như trong không gian.

::: figure fig:bbg-last-scattering {fig=a1-12-last-scattering width=0.8}
Bề mặt tán xạ cuối cùng nhìn từ Trái Đất (không theo tỉ lệ). Ánh sáng từ lớp khí nóng bị ion hóa phía ngoài chỉ đến được với chúng ta từ bề mặt này, 370 000 năm sau Vụ Nổ Lớn. Ngày nay bề mặt ấy cách chúng ta khoảng 45 tỉ năm ánh sáng.
:::

Vậy ánh sáng của bề mặt ấy vẫn phải đến với ta từ mọi hướng. Nó từng là ánh sáng của một vật đen ở 3000 K, và từ đó vũ trụ đã lớn lên 1100 lần. Theo @eq:bbg-temperature, ánh sáng ấy ngày nay phải là bức xạ của một vật đen ở khoảng 3 K, với đỉnh gần $\qty{1}{mm}$, trong vùng vi sóng. @sec:bbg-cmb kể lại nó đã được tìm thấy như thế nào.

::: check chk:bbg-hot-past
1. Vũ trụ lớn lên 2 lần. Số photon trong mỗi mét khối giảm bao nhiêu lần? Còn năng lượng của mỗi photon? Còn nhiệt độ?
2. Vì sao khối lượng riêng của bức xạ giảm nhanh hơn khối lượng riêng của vật chất khi vũ trụ lớn lên?
3. Tìm nhiệt độ của bức xạ ở $z = 9$, khi những thiên hà đầu tiên chiếu sáng.
4. Vì sao hiđrô vẫn bị ion hóa cho đến $\qty{3000}{K}$, chứ không chỉ đến $\qty{158000}{K}$?
:::
