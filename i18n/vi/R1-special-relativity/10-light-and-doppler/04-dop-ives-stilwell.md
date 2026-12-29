---
title: Ives và Stilwell (1938) và các vòng lưu trữ ngày nay
source: content/R1-special-relativity/10-light-and-doppler/04-dop-ives-stilwell.md
source_hash: "33b1135a"
translator: agent
reviewed_by: ""
---

Hiệu ứng Doppler ngang của @sec:dop-any-angle là sự giãn thời gian của một đồng hồ phát ánh sáng. Muốn đo nó, bạn cần những đồng hồ nhanh biết phát sáng, và nguyên tử là những đồng hồ như thế. Mục này kể lại thí nghiệm năm 1938, lần đầu tiên thấy được nhịp chậm của đồng hồ trong các nguyên tử chuyển động, và các thí nghiệm với ion lưu trữ kiểm tra cùng quy luật đó ngày nay.

## Vì sao không nhìn từ bên cạnh

Các nguyên tử hiđrô chuyển động với tốc độ \qty{1000}{km/s} có $\beta = 0{,}0033$. Nhìn ở góc $90°$ so với chuyển động của chúng, ánh sáng của chúng bị dịch đi $\beta^2/2 = 5{,}6 \times 10^{-6}$ tần số (@eq:dop-angle-series). Đó là một độ dịch nhỏ, và số hạng bậc nhất che lấp nó.

Theo @eq:dop-angle-series, độ dịch bậc nhất là $\beta\cos\theta$. Giả sử đường nhìn lệch khỏi $90°$ một góc nhỏ $\delta$. Khi đó $\cos\theta = \pm\sin\delta \approx \pm\delta$, và sai số của độ dịch là $\beta\delta$. Sai số này bằng toàn bộ hiệu ứng ngang khi $\beta\delta = \beta^2/2$, tức là khi $\delta = \beta/2$. Ở $\beta = 0{,}004$, góc đó là \qty{0.002}{rad}, tức $0{,}11°$. Các nguyên tử trong một chùm không cùng chuyển động theo một hướng với độ chính xác như vậy. Vì thế nhìn từ bên cạnh chỉ đo được độ tản của chùm, chứ không đo được đồng hồ của các nguyên tử.

Herbert Ives và G. R. Stilwell nhìn dọc theo chùm. Ánh sáng mà các nguyên tử phát về phía trước và ánh sáng chúng phát về phía sau có độ dịch bậc nhất lớn, ngược dấu nhau. Trung bình của hai vạch chỉ giữ lại độ dịch bậc hai [@ives1938].

## Trung bình của vạch phía trước và vạch phía sau

Cho các nguyên tử chuyển động với tốc độ $\beta c$ trong hệ quy chiếu $S$ của phòng thí nghiệm, và cho chúng phát ánh sáng có bước sóng $\lambda_0$ trong hệ của chính chúng. Một máy quang phổ nhận ánh sáng đi theo góc $\theta$ so với chuyển động. Một gương gửi thêm tới nó ánh sáng rời các nguyên tử theo hướng ngược lại, ở góc $180° - \theta$.

::: derivation der:dop-mean (Trung bình của hai vạch)
Bước sóng bằng $c/f$, nên theo @eq:dop-angle ánh sáng ở góc $\theta$ có

$$
\lambda = \gamma\,(1 - \beta\cos\theta)\,\lambda_0 .
$$

Ở góc $180° - \theta$, côsin đổi dấu. Vậy vạch phía trước và vạch phía sau có

$$
\lambda_\mathrm{f} = \gamma\,(1 - \beta\cos\theta)\,\lambda_0 , \qquad \lambda_\mathrm{b} = \gamma\,(1 + \beta\cos\theta)\,\lambda_0 .
$$

Cộng hai bước sóng lại, các số hạng chứa $\beta\cos\theta$ triệt tiêu nhau. Trung bình của hai vạch là

$$
\frac{\lambda_\mathrm{f} + \lambda_\mathrm{b}}{2} = \gamma\lambda_0 .
$$

Trừ đi $\lambda_0$, rồi khai triển $\gamma = 1 + \beta^2/2 + \dots$ (@eq:pst-gamma-small):

$$
\frac{\lambda_\mathrm{f} + \lambda_\mathrm{b}}{2} - \lambda_0 = (\gamma - 1)\,\lambda_0 \approx \frac{1}{2}\,\beta^2\lambda_0 .
$$ {#eq:dop-mean-shift}
:::

Kết quả đúng với mọi góc $\theta$, nên máy quang phổ không cần nhìn đúng dọc theo chùm. Gương chỉ cần gửi ánh sáng ngược lại theo cùng đường đi, để hai vạch có góc đối nhau. Nửa khoảng cách giữa hai vạch, $\gamma\beta\lambda_0\cos\theta$, cho tốc độ của các nguyên tử ngay trên cùng tấm phim.

Không có giãn thời gian thì trung bình không dịch chuyển. Hãy lấy quy luật của âm thanh, với một nguồn chuyển động với tốc độ $\beta c$ trong một ête đứng yên trong phòng thí nghiệm. Sóng bị dồn lại phía trước và giãn ra phía sau, và $\lambda = (1 \mp \beta\cos\theta)\,\lambda_0$. Khi đó trung bình của hai vạch là $\lambda_0$, không dịch chút nào. Vì thế phép thử rất rõ ràng: trung bình dịch về phía đỏ một lượng $\beta^2\lambda_0/2$ nếu đồng hồ của các nguyên tử chạy chậm, và đứng yên nếu chúng không chạy chậm.

## Thí nghiệm năm 1938

Ives và Stilwell tạo ra các nguyên tử nhanh trong một ống chứa khí hiđrô. Một hiệu điện thế vài kilôvôn tăng tốc các ion $\mathrm{H_2^+}$ và $\mathrm{H_3^+}$, các ion này vỡ ra thành nguyên tử trong chất khí. Mỗi nguyên tử giữ tốc độ của ion sinh ra nó. Ở cùng một hiệu điện thế, ion gồm hai nguyên tử và ion gồm ba nguyên tử nhận cùng một năng lượng, nên bình phương tốc độ của chúng có tỉ số 3 trên 2. Vậy một hiệu điện thế cho các nguyên tử có hai tốc độ, theo tỉ số $\sqrt{3/2}$, và hai bộ vạch trên cùng một tấm phim. Máy quang phổ nhìn dọc theo chùm, và một gương trong ống gửi lại ánh sáng của hướng kia [@ives1938].

Họ chụp vạch H-bêta của hiđrô, ở \qty{486.1}{nm}. Mỗi tấm phim cho thấy vạch của các nguyên tử đứng yên ở giữa, một vạch dịch về phía lam ở một bên và một vạch dịch về phía đỏ ở bên kia. Độ dịch bậc nhất, từ 1 đến \qty{2}{nm}, cho tốc độ của các nguyên tử. Tốc độ này khớp với tốc độ tính từ hiệu điện thế trong phạm vi ba phần trăm. Trung bình của hai vạch dịch nằm lệch vài picômét về phía đỏ so với vạch đứng yên.

::: example ex:dop-hbeta (Vạch H-bêta ở các tốc độ của năm 1938)
*Bài toán.* Trên một tấm phim năm 1938, các nguyên tử sinh ra từ $\mathrm{H_2^+}$ chuyển động với $\beta = 3{,}806 \times 10^{-3}$. (a) Tìm tốc độ của chúng, và hiệu điện thế đã tạo ra tốc độ đó. Ion $\mathrm{H_2^+}$ có năng lượng nghỉ \qty{1877}{MeV}. (b) Tìm bước sóng phía trước và phía sau dọc theo chùm của vạch H-bêta, vạch có bước sóng \qty{486.1}{nm} khi đứng yên. (c) Tìm độ dịch của trung bình hai vạch, và so sánh với \qty{3.45}{pm} mà Ives và Stilwell đo được.

*Lời giải.* (a) Tốc độ là $\beta c = 3{,}806 \times 10^{-3} \times \qty{2.998e5}{km/s} = \qty{1141}{km/s}$. Động năng của ion là $\frac{1}{2}Mv^2 = \frac{1}{2}\beta^2 Mc^2$, và nó bằng $eV$:

$$
eV = \frac{1}{2} \times (3.806 \times 10^{-3})^2 \times \qty{1877e6}{eV} = \qty{13.6e3}{eV} .
$$

Hiệu điện thế là \qty{13.6}{kV}.

(b) Với hệ số $\gamma$, chuỗi của @eq:pst-gamma-small là đủ: $\gamma - 1 = \beta^2/2 = 7{,}24 \times 10^{-6}$. Dọc theo chùm $\cos\theta = 1$, nên theo @der:dop-mean

$$
\lambda_\mathrm{f} = \gamma\,(1 - \beta)\,\lambda_0 = 1.00000724 \times 0.996194 \times \qty{486.1}{nm} = \qty{484.253}{nm} ,
$$

$$
\lambda_\mathrm{b} = \gamma\,(1 + \beta)\,\lambda_0 = 1.00000724 \times 1.003806 \times \qty{486.1}{nm} = \qty{487.954}{nm} .
$$

Hai vạch nằm cách vạch đứng yên \qty{1.85}{nm} về hai phía.

(c) Theo @eq:dop-mean-shift, trung bình dịch đi

$$
\frac{1}{2}\,\beta^2\lambda_0 = 7.24 \times 10^{-6} \times \qty{486.1}{nm} = \qty{3.52e-3}{nm} = \qty{3.52}{pm} .
$$

Giá trị đo được \qty{3.45}{pm} bằng 98 phần trăm giá trị này.

*Kiểm tra.* Trung bình của \qty{484.253}{nm} và \qty{487.954}{nm} là \qty{486.1035}{nm}, lớn hơn \qty{486.1}{nm} một lượng \qty{3.5}{pm}, bằng kết quả (c) trong phạm vi làm tròn. Độ dịch chỉ vào khoảng 1/500 khoảng cách từ mỗi vạch tới vạch giữa, vì thế các tấm phim phải được đọc tới một phần nhỏ của picômét.
:::

@fig:dop-ives cho thấy tám vạch mà Ives và Stilwell đã đo, năm vạch từ các nguyên tử sinh ra từ $\mathrm{H_2^+}$ và ba vạch từ các nguyên tử sinh ra từ $\mathrm{H_3^+}$. Mọi điểm đều nằm gần đường cong của đồng hồ chậm và xa đường không dịch.

::: figure fig:dop-ives {fig=r1-10-ives width=1 interactive=dop-ives}
Độ dịch của trung bình vạch phía trước và vạch phía sau của H-bêta, tính bằng picômét, theo độ dịch bậc nhất $\beta\lambda_0$ tính bằng nanômét, cho tám vạch của Ives và Stilwell năm 1938. Các vòng tròn rỗng ứng với nguyên tử từ $\mathrm{H_2^+}$, các vòng tròn đặc ứng với nguyên tử từ $\mathrm{H_3^+}$. Đường cong màu nhấn là độ dịch của một đồng hồ chậm, $\beta^2\lambda_0/2$, theo @eq:dop-mean-shift. Đường nằm ngang ở số không là độ dịch khi không có giãn thời gian. Các độ dịch đo được nằm trong khoảng từ 0,91 đến 1,04 lần đường cong.
:::

Ives đọc kết quả của mình theo ngôn ngữ của ête, như sự chậm đi của đồng hồ chuyển động trong lí thuyết của Larmor và Lorentz. Con số ông đo được chính là con số của @eq:dop-mean-shift, và cách đọc của cuốn sách này không cần đến ête. Năm 1962, H. I. Mandelberg và L. Witten lặp lại thí nghiệm với các nguyên tử hiđrô có tốc độ tới \qty{2800}{km/s} [@mandelberg1962]. Họ viết hệ số $\gamma$ trong trung bình của hai vạch dưới dạng $(1 - \beta^2)^{-n}$, và tìm được $n = 0{,}498 \pm 0{,}025$, so với giá trị $1/2$ của thuyết tương đối.

## Các vòng lưu trữ ngày nay

Các phiên bản hiện đại dùng những ion chạy vòng trong một vòng lưu trữ, và dùng laser thay cho máy quang phổ. Trong vòng ESR ở Darmstadt, các ion liti $^7\mathrm{Li}^+$ được giữ ở $\beta = 0{,}338$ [@botermann2014]. Khi đứng yên, ion hấp thụ ánh sáng ở hai tần số $\nu_1$ và $\nu_2$ gần \qty{548.5}{nm}, từ hai mức dưới nằm sát nhau lên cùng một mức trên. Một laser chiếu dọc theo chuyển động của các ion, và một laser khác chiếu ngược lại.

Các ion chạy ra xa ánh sáng của laser thứ nhất. Theo @eq:dop-factor với $-\beta$, tần số $\nu_\mathrm{p}$ của nó trong phòng thí nghiệm tới các ion thành $\nu_\mathrm{p}\sqrt{(1 - \beta)/(1 + \beta)}$. Các ion chạy vào ánh sáng của laser thứ hai, ánh sáng này tới chúng thành $\nu_\mathrm{a}\sqrt{(1 + \beta)/(1 - \beta)}$. Mỗi laser được điều chỉnh cho tới khi các ion hấp thụ nó, laser thứ nhất ở một vạch và laser thứ hai ở vạch kia:

$$
\nu_\mathrm{p}\sqrt{\frac{1 - \beta}{1 + \beta}} = \nu_1 , \qquad \nu_\mathrm{a}\sqrt{\frac{1 + \beta}{1 - \beta}} = \nu_2 .
$$

Nhân hai đẳng thức với nhau, các hệ số triệt tiêu, vì hệ số khi lùi xa và hệ số khi tiến lại ở cùng một tốc độ có tích bằng 1 (@sec:dop-doppler):

$$
\nu_\mathrm{a}\,\nu_\mathrm{p} = \nu_1\,\nu_2 .
$$ {#eq:dop-ring-product}

Tốc độ của các ion đã biến mất khỏi đẳng thức. Quy tắc này chỉ đúng nếu đồng hồ của các ion chạy chậm theo hệ số $\gamma$. Không có giãn thời gian thì các ion sẽ nhận $\nu_\mathrm{p}(1 - \beta)$ và $\nu_\mathrm{a}(1 + \beta)$, như một người nghe chuyển động trong không khí lặng (@sec:dop-doppler). Khi đó tích sẽ mang thêm thừa số $1 - \beta^2$. Ở $\beta = 0{,}338$, hai laser có bước sóng \qty{386}{nm} và \qty{780}{nm}, nằm xa về hai phía của vạch đứng yên. Tần số của chúng được đo tới vài phần $10^9$. Hai vế của @eq:dop-ring-product khớp nhau, và căn bậc hai của tỉ số giữa chúng lệch khỏi 1 một lượng $(1{,}5 \pm 2{,}3) \times 10^{-9}$.

Phép thử này nhạy hơn nhiều so với phép thử năm 1938. Không có giãn thời gian thì căn bậc hai đó sẽ lệch khỏi 1 một lượng $\gamma - 1 = 0{,}063$ ở $\beta = 0{,}338$, vào khoảng $\beta^2/2$. Các tác giả chia độ lệch đo được cho $\beta^2 = 0{,}114$, và sai số $2{,}3 \times 10^{-9}$ trở thành giới hạn $2{,}0 \times 10^{-8}$ cho tỉ số đó. Đồng hồ chuyển động với một phần ba tốc độ ánh sáng chạy chậm theo hệ số $\gamma$, chính xác tới khoảng 4 phần $10^8$ của hiệu ứng.

::: check chk:dop-ives-stilwell
1. Ở $\beta = 0{,}003$, trung bình của vạch phía trước và vạch phía sau dịch đi bao nhiêu phần của $\lambda_0$?
2. Vì sao sai số về góc của máy quang phổ không làm hỏng trung bình của hai vạch?
3. Trong vòng lưu trữ, vì sao không cần biết tốc độ của các ion để kiểm tra @eq:dop-ring-product?
:::
