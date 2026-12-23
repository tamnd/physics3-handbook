---
title: Sự lan rộng và sóng nhiệt
source: content/F4-mathematical-methods-for-physics-ii/06-pde/05-pde-spreading.md
source_hash: "a5324720"
translator: agent
reviewed_by: ""
---

Hầm sâu vài mét vẫn mát vào mùa hè và không đóng băng vào mùa đông, và phương trình khuếch tán cho biết vì sao. Mục này dựng nghiệm cho mọi phân bố đầu từ nghiệm của một lượng thả tại một điểm. Sau đó mặt đất được các mùa dẫn dắt. Sóng nhiệt theo năm sinh ra từ đó được đo tới độ sâu một mét ở Nebraska.

## Nghiệm của một lượng thả tại một điểm

Phân bố đầu đơn giản nhất là một lượng thuốc nhuộm $N$ đặt tại một điểm, $x = 0$, ở thời điểm $t = 0$. Phân bố về sau là hàm Gauss của @exr:pde-gaussian-solves,

$$ u(x, t) = N\,G(x, t) , \qquad G(x, t) = \frac{1}{\sqrt{4\pi Dt}}\,\exp\!\left(-\frac{x^2}{4Dt}\right) , $$ {#eq:pde-kernel}

với độ rộng $\sigma = \sqrt{2Dt}$ và diện tích $1$ dưới nhân nhiệt $G$. Thuốc nhuộm ở phần mở đầu có $D = \qty{4.0e-10}{m^2/s}$. Nhân của nó rộng \qty{1.6971}{mm} sau một giờ, \qty{8.3138}{mm} sau một ngày và \qty{14.400}{mm} sau ba ngày (@fig:pde-kernel).

Nhân dựng được nghiệm cho mọi phân bố đầu khác, vì phương trình tuyến tính. Tổng hai nghiệm là một nghiệm, và nghiệm nhân với một số cũng vậy. Cắt phân bố đầu $u_0(x)$ thành các dải mỏng. Dải ở $y$ chứa lượng $u_0(y)\,\mathrm{d}y$, và nó lan ra theo nhân riêng của nó, có tâm tại $y$. Cộng các dải lại:

$$ u(x, t) = \int_{-\infty}^{\infty} G(x - y, t)\,u_0(y)\,\mathrm{d}y . $$ {#eq:pde-superposition}

Mỗi điểm của phân bố về sau là trung bình có trọng số của phân bố đầu, với trọng số là hàm Gauss có độ rộng $\sqrt{2Dt}$. Vì thế phân bố chỉ ngày càng trơn hơn.

Lấy một dải thuốc nhuộm rộng \qty{4}{mm}, với nồng độ $u_0$ bên trong $|x| < a$, $a = \qty{2}{mm}$, và bằng không bên ngoài. @eq:pde-superposition cho tâm là $u(0, t) = u_0\,\mathrm{erf}\bigl(a/(2\sqrt{Dt})\bigr)$, với hàm sai số $\mathrm{erf}\,s = (2/\sqrt{\pi})\int_0^s e^{-v^2}\,\mathrm{d}v$. Tâm giữ \qty{76.141}{\%} nồng độ sau một giờ, \qty{19.011}{\%} sau một ngày và \qty{11.046}{\%} sau ba ngày. Khi dải hẹp hơn nhiều so với $\sqrt{2Dt}$, nó lan ra như một nhân với $N = 2au_0$, và hình dạng lúc đầu không còn thấy nữa.

::: figure fig:pde-kernel {fig=f4-06-kernel width=1}
Nhân nhiệt và tổng các nhân, cho thuốc nhuộm trong gelatin với $D = \qty{4.0e-10}{m^2/s}$. (a) Nhân $G(x, t)$ của @eq:pde-kernel sau một giờ, một ngày (màu nhấn) và ba ngày, theo đơn vị \unit{1/mm}. Mỗi nhân có diện tích $1$. (b) Một dải rộng \qty{4}{mm} (nét đứt) sau một giờ, một ngày (màu nhấn) và ba ngày, theo @eq:pde-superposition. Tâm giảm còn \qty{76.1}{\%}, \qty{19.0}{\%} và \qty{11.0}{\%} so với lúc đầu.
:::

## Không có mặt sóng và không có tốc độ

Vậy thuốc nhuộm có tới mọi điểm cùng một lúc không? Nhân dương tại mọi $x$ với mọi $t > 0$, nên trong mô hình thì có. Tuy vậy lượng ở xa thì cực nhỏ. Sau một ngày nhân thuốc nhuộm bằng \qty{48.511}{\%} đỉnh tại \qty{1}{cm}, \qty{5.5381}{\%} tại \qty{2}{cm} và $9{,}4068\times10^{-6}$ đỉnh tại \qty{4}{cm}. Với nhiệt trong đồng, cách điểm thả \qty{10}{cm}, nhân sau một giây bằng $4{,}37\times10^{-10}$ đỉnh.

Hàm Gauss có đuôi mỏng: ngoài $\sigma$ về một phía chỉ có \qty{15.866}{\%} diện tích, ngoài $2\sigma$ có \qty{2.275}{\%}, và ngoài $3\sigma$ chỉ \qty{0.13499}{\%}. Vì thế tầm với của khuếch tán là vài lần $\sqrt{2Dt}$, và nó tăng theo căn bậc hai của thời gian. Không có mặt sóng nào chạy với một tốc độ. Ở xa trong đuôi, mô hình không còn đúng, vì phân tử sẽ phải chạy nhanh hơn tốc độ nhiệt của chính nó. Lượng ở đó nhỏ hơn hẳn mọi mức mà cảm biến đo được.

## Sóng nhiệt theo năm trong lòng đất

Mặt đất ấm lên vào mùa hè và lạnh đi vào mùa đông, gần như một hàm cosin với chu kì một năm. Mô hình hoá điều đó bằng $T(0, t) = \bar{T} + A_0\cos\omega t$, với tần số góc $\omega = 2\pi/P$ và chu kì $P = \qty{365.25}{d}$, nên $\omega = \qty{1.99102e-7}{s^{-1}}$. Ở sâu bên dưới, đất giữ ở giá trị trung bình $\bar{T}$. Khi đó phương trình nhiệt @eq:pde-heat, với $z$ là độ sâu, có nghiệm

$$ T(z, t) = \bar{T} + A_0\,e^{-z/d}\cos\!\left(\omega t - \frac{z}{d}\right) , \qquad d = \sqrt{\frac{2D}{\omega}} . $$ {#eq:pde-thermal-wave}

Để kiểm tra, viết hàm cosin thành phần thực của $e^{i\omega t}e^{-qz}$. Phương trình nhiệt đòi hỏi $i\omega = Dq^2$, nên $q = (1 + i)\sqrt{\omega/(2D)} = (1 + i)/d$. Phần thực của $q$ cho sự suy giảm, phần ảo cho độ trễ.

Độ dài $d$ là **độ sâu thấm nhiệt**. Cứ mỗi $d$ độ sâu, biên độ giảm đi $e$ lần, và độ trễ tăng thêm một radian, tức $P/(2\pi) = \qty{58.131}{d}$ với sóng theo năm. Các đỉnh sóng chạy xuống với tốc độ $\omega d$, nhưng đó là tốc độ của một hình mẫu do các mùa duy trì. Không có nhiệt nào chảy với tốc độ ấy, và sóng tắt hẳn trong vài lần $d$. Dao động theo ngày có $\omega$ lớn hơn $365{,}25$ lần, nên độ sâu thấm nhiệt của nó nhỏ hơn $\sqrt{365{,}25} = 19{,}111$ lần.

## Năm độ sâu ở Lincoln

Mạng Trạm Khí hậu Tham chiếu Hoa Kỳ ghi nhiệt độ đất mỗi giờ ở năm độ sâu [@diamond2013]. @fig:pde-ground cho thấy một năm ở trạm Lincoln 11 SW tại Nebraska, từ bộ dữ liệu uscrn-soil. Gần mặt đất các đường gồ ghề theo thời tiết từng tuần. Càng xuống sâu, biên độ càng nhỏ, các gợn mờ đi, và đỉnh đến muộn hơn. Ở mỗi độ sâu, khớp $\bar{T} + A\cos\bigl(\omega(t - t_\mathrm{p})\bigr)$ với 8778 giờ cho biên độ $A$. Phép khớp cũng cho ngày $t_\mathrm{p}$ của đỉnh, đếm từ đầu năm 2024.

| độ sâu $z$ | trung bình (°C) | biên độ $A$ (K) | ngày đỉnh $t_\mathrm{p}$ |
|---|---|---|---|
| \qty{5}{cm} | 12,836 | 11,594 | 205,63 |
| \qty{10}{cm} | 12,895 | 10,821 | 209,33 |
| \qty{20}{cm} | 13,120 | 10,652 | 211,46 |
| \qty{50}{cm} | 13,045 | 10,032 | 214,56 |
| \qty{100}{cm} | 12,829 | 8,963 | 220,31 |

Đất thật có theo @eq:pde-thermal-wave không? Phương trình đưa ra hai dự đoán. Lôgarit của biên độ giảm theo đường thẳng, $\ln A = \ln A_0 - z/d$, và ngày đỉnh tăng theo đường thẳng, thêm $P/(2\pi d)$ cho mỗi mét. Hai đường phải cho cùng một $d$. Khớp đường thứ nhất cho $d = \qty{4.1778}{m}$, còn hệ số góc của đường thứ hai, \qty{13.629}{d/m}, cho $d = \qty{4.2653}{m}$ (@fig:pde-ground-fit). Hai giá trị khớp nhau tới \qty{2}{\%}. Với $D = \omega d^2/2$, đất có $D = \qty{1.74e-6}{m^2/s}$ theo biên độ và \qty{1.81e-6}{m^2/s} theo độ trễ.

::: figure fig:pde-ground {fig=f4-06-ground width=1}
Một năm nhiệt độ đất ở Lincoln 11 SW, Nebraska, năm 2024, từ Mạng Trạm Khí hậu Tham chiếu Hoa Kỳ (bộ dữ liệu uscrn-soil). Trung bình ngày ở \qty{5}{cm}, \qty{10}{cm}, \qty{20}{cm}, \qty{50}{cm} và \qty{100}{cm}, mỗi độ sâu một đường, ghi tên ở bên phải. Các gợn thời tiết mờ dần theo độ sâu, biên độ giảm từ \qty{11.6}{K} xuống \qty{9.0}{K}, và đỉnh đến muộn \qty{15}{d} ở \qty{1}{m}.
:::

::: figure fig:pde-ground-fit {fig=f4-06-ground-fit width=1}
Hai phép thử @eq:pde-thermal-wave trên năm độ sâu. (a) Biên độ $A$ theo thang lôgarit đối với độ sâu, với đường khớp $\ln A = \ln A_0 - z/d$, $d = \qty{4.18}{m}$. (b) Ngày đỉnh đối với độ sâu, với đường khớp có hệ số góc \qty{13.6}{d/m}, cho $d = \qty{4.27}{m}$. Các điểm lệch khỏi đường nhiều nhất \qty{3.5}{\%} về biên độ và \qty{2.3}{d} về ngày đỉnh.
:::

Giá trị $D$ này cao so với đất. Sổ tay ghi khoảng \qty{2e-7}{m^2/s} cho đất khô và tới \qty{1e-6}{m^2/s} cho cát ướt. Mô hình lấy một $D$ ở mọi độ sâu và chỉ có nhiệt dẫn truyền. Mưa ngấm xuống mang nhiệt theo, còn đất đóng băng và tuyết làm bề mặt thay đổi vào mùa đông. Vì vậy $D$ khớp được là một giá trị hiệu dụng cho thửa ruộng này trong năm này. Dù vậy mô hình vẫn dự đoán độ trễ từ biên độ tới \qty{2}{\%}.

Một mô hình với các giá trị tròn khớp được cả năm độ sâu: $\bar{T} = \qty{12.9}{°C}$, $A_0 = \qty{11.3}{K}$, $d = \qty{4.2}{m}$, và đỉnh ở bề mặt vào ngày 207, tức 26 tháng 7. @fig:pde-ground-wave theo mô hình ấy xuống sâu. Ở \qty{3.0}{m} biên độ bằng $e^{-3{,}0/4{,}2} = 0{,}48954$ biên độ bề mặt, tức \qty{5.5318}{K}, và đỉnh đến muộn \qty{41.522}{d}.

::: figure fig:pde-ground-wave {fig=f4-06-ground-wave width=1 interactive=pde-ground}
Sóng theo năm của @eq:pde-thermal-wave với $\bar{T} = \qty{12.9}{°C}$, $A_0 = \qty{11.3}{K}$ và $d = \qty{4.2}{m}$, khớp với Lincoln. (a) Một năm ở bề mặt (nét đứt) và ở độ sâu $z = \qty{3.0}{m}$ (màu nhấn). Biên độ giảm còn \qty{5.53}{K}, và đỉnh đến muộn \qty{41.5}{d}. (b) Đường bao $\bar{T} \pm A_0 e^{-z/d}$ theo độ sâu tới \qty{15}{m}, có đánh dấu độ sâu $z$. Trong hình động, thanh trượt đặt độ sâu từ \qty{0}{m} tới \qty{15}{m}, và sóng nhỏ dần và trễ dần.
:::

::: example ex:pde-tenth (Một phần mười biên độ)
Ở độ sâu nào thì biên độ theo năm ở Lincoln giảm còn một phần mười giá trị ở bề mặt, và đỉnh ở đó trễ bao lâu? Dùng $d = \qty{4.2}{m}$, $A_0 = \qty{11.3}{K}$ và đỉnh ở bề mặt vào ngày 207.

*Ước lượng.* Giảm $e$ lần cần \qty{4.2}{m}, và $10$ nằm giữa $e^2$ và $e^3$, nên độ sâu nằm giữa \qty{8.4}{m} và \qty{12.6}{m}.

*Lời giải.* @eq:pde-thermal-wave đòi hỏi $e^{-z/d} = 0{,}1$, nên

$$ z = d\ln 10 = \qty{4.2}{m}\times 2.302585 = \qty{9.6709}{m} . $$

Độ trễ là $z/d = \ln 10$ radian, tức là

$$ \frac{\ln 10}{\omega} = \frac{2.302585}{\qty{1.99102e-7}{s^{-1}}} = \qty{1.1565e7}{s} = \qty{133.85}{d} . $$

Biên độ ở đó là \qty{1.13}{K}, và đỉnh rơi vào ngày 341, đầu tháng Mười hai.

*Kiểm tra.* Đáp số nằm trong khoảng ước lượng, ở $\ln 10 = 2{,}30$ lần độ sâu thấm nhiệt. Tại $z = \pi d = \qty{13.195}{m}$ độ trễ đạt \qty{182.63}{d}, nửa năm, nên đất ở đó ấm nhất vào giữa mùa đông. Biên độ ở đó chỉ bằng $e^{-\pi} = 0{,}0432$ biên độ bề mặt.
:::

Căn hầm ở phần mở đầu giờ đã có số liệu. Ở \qty{3}{m} biên độ chỉ bằng nửa biên độ bề mặt, và ngày ấm nhất đến muộn sáu tuần. Dưới khoảng \qty{10}{m} đất giữ gần đúng nhiệt độ trung bình của năm. Vì thế hang động mát vào mùa hè.

::: check chk:pde-spreading
1. Thuốc nhuộm thả tại một điểm trong gelatin, với $D = \qty{4.0e-10}{m^2/s}$, rộng \qty{1.6971}{mm} sau một giờ. Sau bốn giờ nó rộng bao nhiêu, và đỉnh cao bao nhiêu so với đỉnh lúc một giờ?
2. Một loại đất có $D = \qty{5e-7}{m^2/s}$. Tìm độ sâu thấm nhiệt của sóng theo năm.
3. Biên độ theo năm ở một độ sâu là \qty{4}{K} và biên độ bề mặt là \qty{12}{K}, với $d = \qty{3}{m}$. Điểm đó ở độ sâu nào, và đỉnh ở đó trễ bao lâu?
:::
