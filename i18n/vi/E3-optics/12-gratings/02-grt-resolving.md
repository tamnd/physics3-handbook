---
title: Độ tán sắc và năng suất phân giải
source: content/E3-optics/12-gratings/02-grt-resolving.md
source_hash: "7aa12577"
translator: agent
reviewed_by: ""
---

Cách tử gửi ánh sáng đỏ và ánh sáng vàng theo những hướng khác nhau. Hai vạch D của natri, cách nhau \qty{0.597}{nm}, ra theo gần như cùng một hướng, và mỗi bậc có độ rộng riêng. Khi nào cách tử cho thấy hai vạch thay vì một? Mục này tìm xem góc của một bậc thay đổi nhanh tới đâu theo bước sóng, và bậc rộng bao nhiêu. Tỉ số của hai đại lượng này cho năng suất phân giải. Sau đó mục xét sự chồng bậc, và các rãnh gửi phần lớn ánh sáng vào một bậc.

## Độ tán sắc góc

Giữ ánh sáng tới dưới góc cố định $\theta_\mathrm{i}$, và thay đổi bước sóng một bước nhỏ $\mathrm{d}\lambda$. Bậc $m$ quay đi một góc nhỏ $\mathrm{d}\theta$. Lấy vi phân @eq:grt-equation: vế trái thay đổi $d\cos\theta_m\,\mathrm{d}\theta$, còn vế phải thay đổi $m\,\mathrm{d}\lambda$. Tỉ số của hai bước là **độ tán sắc góc**,
$$ \frac{\mathrm{d}\theta_m}{\mathrm{d}\lambda} = \frac{m}{d\cos\theta_m} . $$ {#eq:grt-dispersion}
Độ tán sắc góc tăng theo bậc và theo số vạch trên milimét. Nó cũng tăng khi tia ló gần sát mặt cách tử, nơi $\cos\theta_m$ nhỏ. Bậc 0 hoàn toàn không tán sắc.

Thay $m/d = (\sin\theta_m - \sin\theta_\mathrm{i})/\lambda$ từ @eq:grt-equation vào @eq:grt-dispersion. Độ tán sắc trở thành $(\sin\theta_m - \sin\theta_\mathrm{i})/(\lambda\cos\theta_m)$. Vậy hai cách tử dùng ở cùng hai góc có cùng độ tán sắc, bất kể chu kì và bậc của chúng. Cách tử thưa vạch dùng ở bậc cao trải ánh sáng ra rộng như cách tử dày vạch dùng ở bậc một.

Đặt một thấu kính tiêu cự $f$ sau cách tử. Như trong máy ảnh, thấu kính đưa mỗi hướng tới một chỗ riêng trong mặt phẳng tiêu (@sec:fop-lens). Một góc quay nhỏ $\mathrm{d}\theta$ dịch ảnh đi $f\,\mathrm{d}\theta$. Nên các màu trải ra trên mặt phẳng tiêu với tốc độ $f\,\mathrm{d}\theta_m/\mathrm{d}\lambda$, tính bằng milimét trên nanômét.

::: example ex:grt-dispersion-na (Hai vạch D trên cách tử 600 vạch trên milimét)
Ánh sáng từ đèn natri tới vuông góc lên một cách tử 600 vạch trên milimét. Tìm góc của các vạch D ở bậc một, độ tán sắc góc ở đó, và góc giữa D1 và D2. Một thấu kính \qty{100}{mm} tạo ảnh quang phổ. Trong mặt phẳng tiêu của thấu kính, hai vạch cách nhau bao xa?

*Ước lượng.* Bậc nằm gần $20^\circ$, ở đó $\cos\theta$ gần bằng 1. Nên độ tán sắc gần bằng $1/d$, khoảng $\qty{6e-4}{rad}$ trên nanômét.

*Lời giải.* Với $d = \qty{1666.7}{nm}$ và bước sóng trung bình \qty{589.29}{nm}, $\sin\theta_1 = 0{,}35357$, nên $\theta_1 = 20{,}71^\circ$ và $\cos\theta_1 = 0{,}9354$. Theo @eq:grt-dispersion,
$$ \frac{\mathrm{d}\theta_1}{\mathrm{d}\lambda} = \frac{1}{\qty{1666.7}{nm} \times 0.9354} = \qty{6.41e-4}{rad/nm} , $$
tức là $0{,}0368^\circ$ trên nanômét. Hai vạch D cách nhau \qty{0.597}{nm}, nên chúng ra lệch nhau $\qty{3.83e-4}{rad}$, tức là $0{,}022^\circ$. Trong mặt phẳng tiêu, chúng cách nhau $\qty{100}{mm} \times \qty{3.83e-4}{rad} = \qty{38}{\micro m}$.

*Kiểm tra.* Góc của hai vạch tính từ @eq:grt-equation là $20{,}697^\circ$ và $20{,}719^\circ$. Chúng chênh nhau $0{,}022^\circ$.
:::

## Độ rộng của một bậc

Riêng độ tán sắc không tách được hai vạch, vì mỗi bậc có một độ rộng. Xét ánh sáng tới vuông góc, khi đó $\phi = 2\pi d\sin\theta/\lambda$. Bậc $m$ nằm tại $\phi = 2\pi m$, và điểm không đầu tiên bên cạnh nằm tại $\phi = 2\pi m + 2\pi/N$ (@sec:grt-equation). Nên từ đỉnh của bậc tới điểm không đầu tiên, $\sin\theta$ tăng thêm $\lambda/(Nd)$. Khi góc thay đổi một lượng nhỏ $\Delta\theta$, $\sin\theta$ thay đổi $\cos\theta_m\,\Delta\theta$. Vì vậy nửa độ rộng của bậc là
$$ \Delta\theta = \frac{\lambda}{Nd\cos\theta_m} = \frac{\lambda}{W\cos\theta_m} , $$ {#eq:grt-width}
trong đó $W = Nd$ là bề rộng của phần cách tử được chiếu sáng. Kết quả này đúng với mọi góc tới.

Tích $W\cos\theta_m$ là bề rộng của cách tử khi nhìn từ hướng của bậc. Nên một bậc hẹp đúng bằng vân sáng giữa của một khe đơn có bề rộng đó (@eq:dif-slit-zeros). Cách tử gửi ánh sáng thành các chùm hẹp vì cùng lí do khiến khe rộng cho ảnh nhiễu xạ hẹp. Trong cả hai trường hợp, ánh sáng đến từ một lỗ rộng.

Chùm tia của ví dụ trên chiếu sáng $W = \qty{2.0}{mm}$ của cách tử, khoảng 1200 vạch. Theo @eq:grt-width, khi đó mỗi vạch D có nửa độ rộng $\qty{3.15e-4}{rad}$. Giá trị này nhỏ hơn góc $\qty{3.83e-4}{rad}$ giữa hai vạch, nên hai bậc không nhập vào nhau.

## Năng suất phân giải

Hai vạch có thể gần nhau tới đâu? Dùng tiêu chuẩn Rayleigh của Chương 10 (@sec:dif-circle). Hai vạch bằng nhau vừa đủ được phân giải khi đỉnh của vạch này rơi vào điểm không đầu tiên của vạch kia [@rayleigh1879]. Khi đó bước nhỏ nhất $\delta\lambda$ mà cách tử phân giải được làm bậc quay đúng bằng nửa độ rộng của nó. Tỉ số $\lambda/\delta\lambda$ là **năng suất phân giải của cách tử**.

::: derivation der:grt-resolving (Năng suất phân giải của cách tử)
Hai vạch cách nhau $\delta\lambda$ ra theo hai hướng lệch nhau $(\mathrm{d}\theta_m/\mathrm{d}\lambda)\,\delta\lambda$. Ở giới hạn, góc này bằng nửa độ rộng của @eq:grt-width:
$$ \frac{m}{d\cos\theta_m}\,\delta\lambda = \frac{\lambda}{Nd\cos\theta_m} . $$
Thừa số $d\cos\theta_m$ có mặt ở cả hai vế và bị triệt tiêu. Còn lại $m\,\delta\lambda = \lambda/N$, nên
$$ \mathcal{R} = \frac{\lambda}{\delta\lambda} = mN . $$ {#eq:grt-resolving}
:::

A1 đã tìm ra cùng quy tắc này từ pha của điểm không đầu tiên (@eq:spc-resolving-power). Năng suất phân giải không chứa chu kì, cũng không chứa các góc. Chỉ bậc và số vạch được chiếu sáng là đáng kể.

Quy tắc này còn đọc được theo cách thứ hai. Theo hướng của bậc $m$, đường đi từ khe được chiếu sáng cuối cùng dài hơn đường đi từ khe đầu tiên một đoạn $Nd(\sin\theta_m - \sin\theta_\mathrm{i}) = mN\lambda$. Nên $\mathcal{R}$ là hiệu đường đi lớn nhất ngang qua cách tử, tính bằng số bước sóng. Ánh sáng của khe cuối tới muộn hơn ánh sáng của khe đầu một thời gian $\tau = mN\lambda/c$. Viết theo tần số, @eq:grt-resolving trở thành $\delta\nu = 1/\tau$. Etalon của Chương 9 tuân theo cùng định luật, với ánh sáng bị trễ do đi lại nhiều lần giữa hai gương (@sec:fpi-etalon).

Hiệu đường đi cũng đặt ra một giới hạn trên. Hiệu đó bằng $W(\sin\theta_m - \sin\theta_\mathrm{i})$, và mỗi sin nằm giữa $-1$ và 1. Nên
$$ \mathcal{R} \le \frac{2W}{\lambda} . $$ {#eq:grt-resolving-max}
Cách tử rộng \qty{25}{mm} phân giải được nhiều nhất $\lambda/84\,800$ ở \qty{589}{nm}, dù vạch của nó thế nào. Với cách tử có bề rộng cho trước, dùng ở các góc cho trước, thêm vạch trên milimét không giúp ích gì. Điều có ích là cách tử rộng hơn, hoặc góc lớn hơn.

::: example ex:grt-sodium-r (Năng suất phân giải cho hai vạch D)
Tìm năng suất phân giải cần để tách hai vạch D của natri, ở \qty{588.995}{nm} và \qty{589.592}{nm}. Ở bậc một, ánh sáng phải phủ một phần rộng bao nhiêu của cách tử 600 vạch trên milimét? Còn trên đĩa DVD, với 1351 vạch trên milimét, thì sao?

*Ước lượng.* Hai vạch chênh nhau khoảng một phần nghìn bước sóng của chúng. Nên ở bậc một phải chiếu sáng khoảng một nghìn vạch.

*Lời giải.* Bước sóng trung bình là \qty{589.29}{nm} và bước là \qty{0.597}{nm}. Nên
$$ \mathcal{R} = \frac{\qty{589.29}{nm}}{\qty{0.597}{nm}} = 987 . $$
Theo @eq:grt-resolving, bậc một cần khoảng 987 vạch được chiếu sáng. Với 600 vạch trên milimét, các vạch này chiếm $987/\qty{600}{mm^{-1}} = \qty{1.65}{mm}$. Trên đĩa DVD, chúng chiếm $987/\qty{1351}{mm^{-1}} = \qty{0.73}{mm}$. Ở bậc hai, chỉ cần một nửa số vạch đó.

*Kiểm tra.* Ánh sáng của ví dụ trước phủ \qty{2.0}{mm}, tức là 1200 vạch. Con số này lớn hơn 987, đúng như hai bậc tách rời của ví dụ đó đã cho thấy.
:::

@fig:grt-resolve cho thấy hai vạch D ở bậc một qua 500, 987 và 2000 vạch được chiếu sáng. Với 500 vạch, hai vạch tạo thành một đỉnh rộng. Với 987 vạch, vạch yếu hơn là D1 chỉ hiện ra như một chỗ gồ bên sườn của D2. Chỗ lõm trước nó chỉ sâu 1 đến 2 phần trăm. Vì thế tiêu chuẩn Rayleigh được phát biểu cho hai vạch bằng nhau, khi đó chỗ lõm hạ xuống 0,81 độ cao của các đỉnh. Với 2000 vạch, hai vạch tách hẳn nhau, với một điểm không ở giữa.

::: figure fig:grt-resolve {fig=e3-12-resolve width=1 interactive=grt-resolve}
Hai vạch D của natri ở bậc một, tính từ @eq:grt-pattern, với D2 sáng gấp đôi D1. (a) 500 vạch được chiếu sáng: một đỉnh. (b) 987 vạch được chiếu sáng, đúng giới hạn $\mathcal{R} = 987$: D1 hiện ra như một chỗ gồ, với chỗ lõm sâu 1 đến 2 phần trăm trước nó. (c) 2000 vạch được chiếu sáng: hai đỉnh tách rời. Trong hình động, hãy thay đổi số vạch được chiếu sáng, bậc và khoảng cách giữa hai vạch, rồi tìm chỗ cặp vạch nhập làm một.
:::

Vậy cách tử của đĩa DVD tách được hai vạch D. Chỉ cần ánh sáng phủ một milimét đĩa và không có gì khác làm nhòe vạch. Dù vậy, kính quang phổ DVD của A1 vẫn làm nhòe chúng. Nguyên nhân nằm ở khe và camera của kính, như @sec:grt-spectrometer cho thấy.

Điều này cũng trả lời câu hỏi của @fig:grt-predict. Tấm bìa chỉ để lại một nửa số vạch được chiếu sáng, nên $\mathcal{R}$ giảm một nửa. Các đỉnh giữ nguyên vị trí, vì các góc của @eq:grt-equation không phụ thuộc vào $N$. Nhưng mỗi đỉnh rộng gấp đôi, và nếu $\mathcal{R}$ giảm xuống dưới 987 thì hai đỉnh nhập làm một. Cách tử cùng bề rộng với số vạch trên milimét gấp đôi làm $N$ tăng gấp đôi. Ở bậc một, nó cũng làm $\sin\theta_m$ tăng gấp đôi, nên @eq:grt-resolving-max cho phép $\mathcal{R}$ lớn hơn. Bạn thấy hai đỉnh cách xa nhau hơn gấp đôi, vì cả $m/d$ lẫn $1/\cos\theta_m$ đều tăng. Mỗi bậc chỉ rộng thêm một chút, khoảng một phần ba khi so 1200 với 600 vạch trên milimét.

## Khoảng phổ tự do

Theo @eq:grt-equation, góc của một bậc chỉ phụ thuộc vào tích $m\lambda$. Nên bước sóng $\lambda$ ở bậc $m + 1$ ra cùng hướng với bước sóng $\lambda(m + 1)/m$ ở bậc $m$. Đầu thu đặt ở góc đó nhận cả hai. Đi từ $\lambda$ lên phía bước sóng dài ở bậc $m$, sự chồng bậc bắt đầu tại $\lambda(m + 1)/m$. Khoảng bước sóng không bị chồng là khoảng phổ tự do của Chương 9, ở đây bằng
$$ \Delta\lambda_\mathrm{FSR} = \frac{\lambda}{m} . $$ {#eq:grt-fsr}

@fig:grt-overlap cho thấy sự chồng bậc. Ở bậc một, ánh sáng từ \qty{400}{nm} tới \qty{800}{nm} không bị chồng. Bậc hai của \qty{400}{nm} bắt đầu đúng chỗ bậc một của \qty{800}{nm}. Máy ảnh điện thoại ghi được rất ít ánh sáng có bước sóng dài hơn khoảng \qty{700}{nm}, nên bậc một của nó không bị chồng. Máy quang phổ đọc cả ánh sáng lam lẫn hồng ngoại thì cần kính lọc màu để chặn các sóng ngắn của bậc cao.

::: figure fig:grt-overlap {fig=e3-12-overlap width=0.9}
Bước sóng tới mỗi hướng, với cách tử 600 vạch trên milimét và ánh sáng tới vuông góc. Mỗi đường là một bậc, $\lambda = d\sin\theta/m$. Đầu thu đặt ở một góc cố định, vẽ bằng đường thẳng đứng nét đứt. Nó nhận \qty{800}{nm} ở bậc một, \qty{400}{nm} ở bậc hai và \qty{267}{nm} ở bậc ba. Dải tô bóng đánh dấu ánh sáng từ 400 tới \qty{700}{nm} mà máy ảnh điện thoại ghi được.
:::

Hãy so sánh cách tử với etalon của Chương 9. Etalon có bậc cao và khoảng phổ tự do rất nhỏ, \qty{0.035}{nm} khi hai gương cách nhau \qty{5}{mm}. Cách tử ở bậc một có khoảng phổ tự do hàng trăm nanômét, nhưng năng suất phân giải nhỏ hơn nhiều. Tỉ số giữa khoảng phổ tự do và bước nhỏ nhất phân giải được là $(\lambda/m)/(\lambda/mN) = N$. Với cách tử, số vạch được chiếu sáng đóng vai trò của độ mịn. Vì thế hai dụng cụ bổ sung cho nhau: cách tử tìm bước sóng gần đúng, rồi etalon đọc nó thật chính xác.

## Cách tử blaze

Cách tử có khe mảnh hay rãnh trơn gửi phần lớn ánh sáng vào bậc 0. Bậc đó không tán sắc, nên trong máy quang phổ ánh sáng của nó bị lãng phí. **Cách tử blaze** đưa ánh sáng tới chỗ có ích. Rãnh của nó có mặt cắt hình răng cưa. Mỗi rãnh có một mặt phẳng nhỏ, gọi là mặt rãnh, nghiêng một góc blaze $\theta_\mathrm{B}$ so với bề mặt cách tử (@fig:grt-blaze).

Mỗi mặt rãnh là một gương nhỏ rộng khoảng $d$. Giống như khe, nó gửi ánh sáng vào một đường bao. Ở đây đường bao có tâm theo hướng phản xạ gương trên chính mặt rãnh. Các bậc giữ các góc của @eq:grt-equation, vốn chỉ phụ thuộc vào $d$. Độ nghiêng của mặt rãnh dời đường bao lên một bậc được chọn. Lựa chọn thường gặp là cách bố trí Littrow. Khi đó mặt rãnh quay về phía chùm tới, và hướng phản xạ gương của nó chỉ thẳng ngược lại. Vậy $\theta_\mathrm{L} = \theta_\mathrm{B}$, và @eq:grt-littrow cho bước sóng blaze:
$$ 2d\sin\theta_\mathrm{B} = m\lambda_\mathrm{B} . $$ {#eq:grt-blaze}

Tại $\lambda_\mathrm{B}$, đường bao của một mặt rãnh có các điểm không nằm đúng trên mọi bậc khác. Nên trong mô hình đơn giản này, toàn bộ ánh sáng đi vào bậc $m$. Ở các bước sóng khác, phần ánh sáng này giảm đi. Ở bậc một, nó giảm còn một nửa tại $0{,}69\lambda_\mathrm{B}$ và tại $1{,}80\lambda_\mathrm{B}$ (@exr:grt-blaze-range). Cách tử 1200 vạch trên milimét có bước sóng blaze \qty{500}{nm} ở bậc một thì có $\sin\theta_\mathrm{B} = \qty{500}{nm}/(2 \times \qty{833.3}{nm}) = 0{,}300$. Các mặt rãnh của nó nghiêng $17{,}5^\circ$, và nó làm việc tốt từ khoảng 350 tới \qty{900}{nm}.

::: figure fig:grt-blaze {fig=e3-12-blaze width=1}
Cách tử blaze, hình phác không theo tỉ lệ. (a) Các rãnh răng cưa, mỗi rãnh có một mặt rãnh nghiêng $\theta_\mathrm{B}$. Trong cách bố trí Littrow, ánh sáng tới dọc theo pháp tuyến của các mặt rãnh, và bậc một của $\lambda_\mathrm{B}$ quay thẳng ngược lại. (b) Phần ánh sáng ở các bậc $-1$, 0 và 1 theo $\lambda/\lambda_\mathrm{B}$, trong mô hình đơn giản coi mỗi mặt rãnh là một gương. Tại $\lambda_\mathrm{B}$, bậc 1 nhận toàn bộ ánh sáng.
:::

::: check chk:grt-resolving
1. Một cách tử 1200 vạch trên milimét được dùng ở bậc một tại \qty{500}{nm}, với ánh sáng tới vuông góc. Tìm độ tán sắc góc theo độ trên nanômét.
2. Một chùm tia chiếu sáng \qty{5.0}{mm} của một cách tử 300 vạch trên milimét. Tìm năng suất phân giải ở bậc một và ở bậc ba.
3. Một cách tử được dùng ở bậc hai. Tìm khoảng phổ tự do của nó tại \qty{600}{nm}.
4. Một cách tử 600 vạch trên milimét có bước sóng blaze \qty{1000}{nm} ở bậc một. Ở bậc hai, bước sóng blaze của nó là bao nhiêu?
:::
