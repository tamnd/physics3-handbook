---
title: Một mô hình của trọng lực
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/06-rpt-gravity-model.md
source_hash: "125d267f"
translator: agent
reviewed_by: ""
---

Làm sao kiểm tra một giá trị của $g$ mà bạn đo ở nhà? Không có dụng cụ chuẩn nào đặt trong bếp. Tuy vậy, các nhà trắc địa có một mô hình cho trọng lực của Trái Đất ở mọi nơi từ vĩ độ và độ cao của nơi đó. Trên đất liền giữa vĩ độ 60° Nam và 60° Bắc, nó đúng tốt hơn 1 phần nghìn. Mục này dựng mô hình đó, nói nó bỏ qua điều gì, và biến nó thành một giá trị đối chiếu có độ bất định.

## Trọng lực trên elipxoit

Trái Đất gần với một elipxoit tròn xoay, dẹt ở hai cực khoảng 1 phần 298 và quay mỗi ngày một vòng. Trên một vật như thế, trọng lực ở xích đạo yếu hơn vì hai lí do. Xích đạo nằm xa tâm hơn, và sự quay kéo ra ngoài mạnh nhất ở đó. Hệ Trắc địa Thế giới 1984 (WGS 84) cố định elipxoit và tốc độ quay của nó. Cùng với chúng, nó cố định trọng lực trên bề mặt elipxoit, gọi là trọng lực chuẩn. Ở vĩ độ trắc địa $\varphi$, trọng lực chuẩn theo công thức dạng đóng của Somigliana [@nima2000]:
$$ \gamma_0(\varphi) = \gamma_\mathrm{e}\, \frac{1 + k_\mathrm{s} \sin^2\varphi}{\sqrt{1 - e^2 \sin^2\varphi}} , $$ {#eq:rpt-somigliana}
với $\gamma_\mathrm{e} = \qty{9.7803253359}{m/s^2}$ ở xích đạo, $k_\mathrm{s} = 0{,}00193185265241$ và bình phương tâm sai $e^2 = 0{,}00669437999014$. Trọng lực chuẩn đi từ $\qty{9.780325}{m/s^2}$ ở xích đạo, qua 9,806198 m/s² ở 45°, đến 9,832185 m/s² ở hai cực (@fig:rpt-gravity). Bộ dữ liệu `normal-gravity` (trong `data/S14/normal-gravity/extract/`) liệt kê nó cách nhau 5° và ở một vài thành phố. Gần 21°, nó tăng 0,00060 m/s² cho mỗi độ vĩ; gần 45°, nó tăng 0,00091 m/s². Vĩ độ mà bản đồ hay điện thoại cho là vĩ độ trắc địa của WGS 84, và với độ chính xác 0,01° thì nó đủ tốt.

::: figure fig:rpt-gravity {fig=f2-13-gravity width=1 interactive=rpt-gravity}
Mô hình trọng lực chuẩn và các độ lớn có ý nghĩa khi so một giá trị $g$ đo ở nhà với nó. (a) Trọng lực chuẩn $\gamma_0$ của @eq:rpt-somigliana theo vĩ độ, với các chấm ở Hà Nội và Oslo. Một chấm rỗng ở 49,21° đánh dấu nơi nó bằng 9,8100 m/s² của các số đọc mô phỏng. (b) Sáu độ lớn tính bằng m/s² trên thang lôgarit. Từ trên xuống là độ thay đổi từ xích đạo đến cực, độ bất định mở rộng của bài thực hành ở Chương 12 và độ thay đổi qua 1 km độ cao. Tiếp theo là căn quân phương của nhiễu trọng lực trên đất liền, độ thay đổi qua 10 m độ cao, và số hạng chứa $h^2$ ở 1 km. Trong hình động, bạn đặt vĩ độ, độ cao và một giá trị đo, rồi đọc khoảng cách của nó tới mô hình.
:::

## Độ cao

Trọng lực giảm theo độ cao so với elipxoit. Đến bậc hai theo độ cao $h$ [@nima2000],
$$ \gamma(\varphi, h) = \gamma_0(\varphi) \left[ 1 - \frac{2}{a}\left(1 + f + m - 2f\sin^2\varphi\right) h + \frac{3}{a^2}\, h^2 \right] . $$ {#eq:rpt-gamma-h}
Ở đây $a = \qty{6378137}{m}$ là bán trục lớn và $f = 1/298{,}257223563$ là độ dẹt. Số $m = 0{,}00344978650684$ so sánh sự quay với trọng lực ở xích đạo. Số hạng bậc nhất là gradien không khí tự do. Ở 45° nó bằng $\qty{3.086e-6}{s^{-2}}$, nên trọng lực giảm 0,0031 m/s² cho mỗi kilômét độ cao. Một quả cầu có bán kính trung bình 6371 km sẽ cho $2g/R = \qty{3.078e-6}{s^{-2}}$, và hình dạng cùng sự quay góp phần còn lại. Gradien hầu như không phụ thuộc vĩ độ: nó bằng $\qty{3.0877e-6}{s^{-2}}$ ở xích đạo và $\qty{3.0834e-6}{s^{-2}}$ ở hai cực. Số hạng chứa $h^2$ thêm $\qty{7.2e-7}{m/s^2}$ ở 1 km.

Độ cao trong @eq:rpt-gamma-h được đo từ elipxoit. Bản đồ và điện thoại cho độ cao so với mực nước biển, khác nó một lượng bằng độ cao của geoid. Trên đất liền giữa vĩ độ 60° Nam và 60° Bắc, hiệu đó nằm trong khoảng từ $-99$ m đến $+87$ m [@hirt2013]. Ngay cả 100 m cũng chỉ dời $\gamma$ đi $\qty{3.1e-4}{m/s^2}$, bằng 2 phần trăm $u_\mathrm{c}$ của bài thực hành. Vì vậy, với một bài thực hành ở nhà, độ cao so với mực nước biển là đủ. Một tầng nhà, 3 m, làm $\gamma$ thay đổi $\qty{9.3e-6}{m/s^2}$.

::: example ex:rpt-normal (Trọng lực chuẩn ở hai nơi)
Tìm trọng lực chuẩn (a) ở vĩ độ 21,0° và cao 10 m so với elipxoit, và (b) ở 52,0° và 50 m.

*Trên elipxoit.* @eq:rpt-somigliana cho $\gamma_0 = \qty{9.786960}{m/s^2}$ ở 21,0° và $\gamma_0 = \qty{9.812474}{m/s^2}$ ở 52,0°.

*Độ cao.* Số hạng không khí tự do của @eq:rpt-gamma-h bớt đi $\qty{3.09e-5}{m/s^2}$ cho 10 m và $\qty{15.43e-5}{m/s^2}$ cho 50 m. Số hạng chứa $h^2$ nhỏ hơn $10^{-8}$ m/s² trong cả hai trường hợp.

*Kết quả.* (a) $\gamma = \qty{9.786929}{m/s^2}$. (b) $\gamma = \qty{9.812320}{m/s^2}$.

*Kiểm tra.* Bộ dữ liệu cho 9,786978 m/s² ở Hà Nội, tại vĩ độ 21,03° trên elipxoit. Phần 0,03° thêm vào cộng khoảng $0{,}03 \times 0{,}00060 = \qty{0.000018}{m/s^2}$ vào $\gamma_0$ của (a), cho 9,786978 m/s².
:::

## Điều mà mô hình bỏ qua

Trọng lực chuẩn thuộc về một elipxoit trơn. Trái Đất thật có núi, thung lũng và những lớp đá có khối lượng riêng khác nhau. Vì thế $g$ ở một nơi khác $\gamma$ ở cùng điểm đó, và hiệu này được gọi là nhiễu trọng lực. Mô hình GGMplus vẽ bản đồ của nó trên một lưới cỡ 200 m phủ toàn bộ đất liền giữa vĩ độ 60° Nam và 60° Bắc [@hirt2013]. Lưới có chừng ba tỉ điểm. Trên các điểm đó, nhiễu có căn quân phương bằng $\qty{0.00048}{m/s^2}$. Nó nằm trong khoảng từ $-0{,}00456$ đến $+0{,}00714$ m/s², còn bản thân $g$ đi từ 9,76392 đến 9,81974 m/s².

Với một nơi mà bạn chưa tra nhiễu, hãy coi nhiễu là một đầu vào Loại B. Ước lượng của nó bằng không, và độ bất định chuẩn của nó là căn quân phương trên đất liền, $u_\mathrm{d} = \qty{0.00048}{m/s^2}$. Đó là giá trị đối chiếu có độ bất định. Một phép đo có $u$ lớn hơn nhiều so với $u_\mathrm{d}$ dùng được nó như vậy. Một phép đo có $u$ gần $u_\mathrm{d}$ cần nhiễu của chính nơi đo, và GGMplus cho nhiễu đó.

## Phép so sánh

Một giá trị $g$ đo được, với độ bất định chuẩn $u_\mathrm{c}$, được so với mô hình ở cùng nơi bằng
$$ \zeta = \frac{g - \gamma(\varphi, h)}{\sqrt{u_\mathrm{c}^2 + u_\mathrm{d}^2}} . $$ {#eq:rpt-zeta-model}
Đây là $\zeta$ của @eq:cmb-compatible, với mô hình là kết quả thứ hai. Nó đúng khi hai kết quả không chung đầu vào nào, và điều đó đúng ở đây, vì mô hình không dùng số đọc nào của bạn. Nó cũng coi các độ bất định của $\varphi$ và $h$ là nhỏ. Một vĩ độ chính xác đến 0,01° và một độ cao chính xác đến 10 m dời $\gamma$ ít hơn $\qty{1e-5}{m/s^2}$ và $\qty{3.1e-5}{m/s^2}$. Như trước, hai kết quả tương thích khi $\lvert \zeta \rvert \le 2$.

::: check chk:rpt-gravity
1. Trọng lực chuẩn thay đổi bao nhiêu từ xích đạo đến cực? Hãy nêu hai lí do.
2. Bạn mang một trọng lực kế từ tầng trệt lên nóc một tòa nhà cao 120 m. Số đọc của nó giảm bao nhiêu?
3. Một kết quả có $u_\mathrm{c} = \qty{0.0003}{m/s^2}$. Nó có dùng được $u_\mathrm{d} = \qty{0.00048}{m/s^2}$ cho mô hình không, hay phải tìm nhiễu ở nơi đo của nó?
:::
