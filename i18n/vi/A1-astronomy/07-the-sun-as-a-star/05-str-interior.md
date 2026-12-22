---
title: Bên trong Mặt Trời
source: content/A1-astronomy/07-the-sun-as-a-star/05-str-interior.md
source_hash: 399e42ac
translator: agent:m1ch08
reviewed_by: ""
---

Không ánh sáng nào từ tâm Mặt Trời đến được với ta, vậy mà @sec:str-fusion đã dùng nhiệt độ tâm mười lăm triệu kelvin. Con số ấy đến từ trọng lượng của Mặt Trời. Khí ở mỗi độ sâu phải đỡ toàn bộ lượng khí nằm phía trên nó. Chỉ riêng điều kiện này đã cho áp suất và nhiệt độ của lõi, sai lệch không quá vài lần. Sau đó hai sứ giả kiểm chứng kết quả. Sứ giả thứ nhất là ánh sáng, phải đi con đường dài và quanh co mới ra được ngoài. Sứ giả thứ hai là neutrino, thoát ra ngay lập tức.

## Khí tự đỡ lấy mình

Mặt Trời không sụp vào trong, cũng không nổ bung ra. Mỗi phần của nó đứng yên dưới tác dụng của các lực đặt lên nó. Xét khối khí nhỏ ở bán kính $r$, diện tích đáy $A$, bề dày $\mathrm{d}r$, @fig:str-shell. Khí phía dưới đẩy khối khí ra ngoài với lực $P(r)\,A$, còn khí phía trên đẩy nó vào trong với lực $P(r + \mathrm{d}r)\,A$. Hấp dẫn cũng kéo nó vào trong. Theo định lí vỏ cầu, @eq:shell-theorem, chỉ khối lượng $m$ nằm trong bán kính $r$ hút khối khí, như thể toàn bộ khối lượng ấy dồn ở tâm. Khối khí có khối lượng $\rho A\,\mathrm{d}r$, và ba lực triệt tiêu nhau khi
$$ \frac{\mathrm{d}P}{\mathrm{d}r} = -\frac{G m \rho}{r^2} . $$ {#eq:str-hydrostatic}
Đây là cân bằng thủy tĩnh, chính sự cân bằng đỡ lấy không khí quanh Trái Đất và nước dưới biển. Tập A2 dựng nên cả những ngôi sao hoàn chỉnh từ phương trình này. Ở đây nó cho biết áp suất phải tăng liên tục từ ngoài vào trong, vì mỗi lớp mang trọng lượng của tất cả các lớp phía trên.

::: figure fig:str-shell {fig=a1-07-shell width=0.6}
Các lực tác dụng lên khối khí nhỏ bên trong ngôi sao. Áp suất từ phía dưới đẩy nó ra ngoài, áp suất từ phía trên đẩy nó vào trong. Khối lượng $m(r)$ bên trong hình cầu tô màu kéo nó về phía tâm. Khi cân bằng, lực đẩy từ phía dưới bằng tổng hai lực kia. Hình không theo tỉ lệ.
:::

## Áp suất và nhiệt độ của lõi

@eq:str-hydrostatic đúng ở mọi bán kính, nhưng ta chỉ biết khối lượng và bán kính của Mặt Trời. Dù vậy, dạng thô của phương trình cũng đủ cho ta áp suất ở tâm.

::: example ex:str-central-pressure (Áp suất ở tâm Mặt Trời)
Dùng @eq:str-hydrostatic, ước tính áp suất ở tâm Mặt Trời.

Áp suất giảm từ $P_\mathrm{c}$ ở tâm xuống gần bằng không ở bề mặt, nên tính trung bình $\mathrm{d}P/\mathrm{d}r$ vào khoảng $-P_\mathrm{c}/R_\odot$. Các đại lượng còn lại lấy giá trị tròn: $m \approx M_\odot$, $r \approx R_\odot$ và $\rho \approx M_\odot/R_\odot^3$. Khi đó
$$ P_\mathrm{c} \approx \frac{G M_\odot^2}{R_\odot^4} = \frac{\const{G} \times (\qty{1.988e30}{kg})^2}{(\qty{6.957e8}{m})^4} = \qty{1.1e15}{Pa} , $$
gấp mười tỉ lần áp suất không khí.
:::

Mô hình tính kĩ lưỡng cho $\qty{2.31e16}{Pa}$ [@vinyoles2017], lớn hơn hai mươi lần. Ước tính bị thấp vì ở tâm, Mặt Trời đặc hơn mức trung bình rất nhiều, như phần sau sẽ cho thấy. Tuy vậy, chỉ từ ba con số, ước tính đã cho đúng cỡ độ lớn.

Nhiệt độ suy ra từ định luật chất khí. Lõi là chất khí gồm các hạt nhân trần và electron tự do, nên $P = \rho\, k_\mathrm{B} T / \bar m$, trong đó $\bar m$ là khối lượng trung bình của một hạt. Với hỗn hợp hiđrô và heli của Mặt Trời, tính cả electron, $\bar m$ vào khoảng $0.6\, m_\mathrm{u}$. Thay các ước tính của $P_\mathrm{c}$ và $\rho$ vào:
$$ T_\mathrm{c} \approx \frac{G M_\odot \bar m}{k_\mathrm{B} R_\odot} = \frac{\const{G} \times \qty{1.988e30}{kg} \times 0.6 \times \const{m_u}}{\const{k_B} \times \qty{6.957e8}{m}} = \qty{1.4e7}{K} . $$
Mô hình cho $\qty{1.56e7}{K}$ [@vinyoles2017]. Kết quả này gần đúng hơn mức ta có quyền chờ đợi ở một phép ước tính. Cả áp suất lẫn khối lượng riêng trong ước tính đều thấp khoảng 20 lần, nên khi lấy tỉ số, hai sai số triệt tiêu nhau.

## Mô hình Mặt Trời

Mô hình Mặt Trời bổ sung vào @eq:str-hydrostatic các định luật cho biết năng lượng sinh ra trong lõi thế nào và được mang ra ngoài ra sao. Máy tính giải các phương trình ấy từng lớp một, và cho mô hình tiến dần từ Mặt Trời lúc trẻ đến ngày nay. Đến cuối, mô hình phải có đúng khối lượng, bán kính, độ trưng và tuổi của Mặt Trời thật. @fig:str-model là một mô hình như thế, B16-GS98 [@vinyoles2017].

::: figure fig:str-model {fig=a1-07-model width=1}
Mô hình Mặt Trời B16-GS98 [@vinyoles2017]. Mỗi đường cong là tỉ số giữa đại lượng và giá trị lớn nhất của nó: nhiệt độ, khối lượng riêng, khối lượng bên trong bán kính $r$ và độ trưng qua mặt cầu bán kính $r$. Ở tâm, $T_\mathrm{c} = \qty{1.56e7}{K}$ và $\rho_\mathrm{c} = \qty{1.51e5}{kg/m^3}$. Bên ngoài $0.712\,R_\odot$, khí được đối lưu khuấy trộn.
:::

Ở tâm, khối lượng riêng là $\qty{1.51e5}{kg/m^3}$, gấp mười ba lần chì, nhưng khí nóng đến mức vẫn là khí. Công suất sinh ra trong lõi nhỏ: 99 phần trăm đến từ bên trong $0.26\,R_\odot$, vùng chứa khoảng một nửa khối lượng. Ở đó, 4,6 tỉ năm nhiệt hạch đã biến khoảng một nửa lượng hiđrô thành heli. Ở tâm, hiđrô chiếm 0,35 khối lượng, so với 0,74 ở bề mặt.

Bên ngoài $0.712\,R_\odot$, khí sôi như nước trong nồi. Những dòng khí bốc lên và chìm xuống mang năng lượng đi nốt chặng cuối, đồng thời giữ cho các lớp ngoài luôn được trộn đều. Mặt Trời ngân vang bởi sóng âm truyền qua lòng nó. Tần số của các sóng này, đo ở bề mặt, cho thấy đáy vùng đối lưu nằm ở $0.713\,R_\odot$, rất khớp với mô hình [@vinyoles2017].

## Ánh sáng đi chậm

Năng lượng sinh ra trong lõi thoát ra dưới dạng ánh sáng, nhưng không theo đường thẳng. Khí bên trong Mặt Trời đặc và bị ion hóa hoàn toàn. Photon chỉ đi được một quãng ngắn là bị electron hay ion tán xạ hoặc hấp thụ, và mỗi lần như thế nó lại lên đường theo một hướng ngẫu nhiên. Đường đi của photon là bước ngẫu nhiên, @fig:str-random-walk.

::: figure fig:str-random-walk {fig=a1-07-random-walk width=0.6 interactive=str-random-walk}
Bước ngẫu nhiên gồm $N = 400$ bước cùng độ dài $\ell$, mỗi bước theo một hướng ngẫu nhiên. Đường đi kết thúc gần đường tròn nét đứt bán kính $\sqrt{N}\,\ell = 20\,\ell$, ngắn hơn rất nhiều so với 400 bước nối thẳng hàng.
:::

Sau $N$ bước dài $\ell$ theo các hướng ngẫu nhiên, điểm cuối không cách điểm xuất phát $N\ell$. Khoảng cách điển hình chỉ là
$$ d = \sqrt{N}\,\ell , $$ {#eq:str-random-walk}
vì các bước triệt tiêu nhau một phần. Muốn thoát ra từ tâm, photon cần $d = R_\odot$, tức $N = (R_\odot/\ell)^2$ bước. Toàn bộ quãng đường nó đi là $N\ell = R_\odot^2/\ell$, và với tốc độ ánh sáng, nó mất thời gian $t = R_\odot^2/(\ell c)$.

Độ dài bước phụ thuộc vào độ sâu, từ dưới một milimét nhiều ở gần tâm đến dài hơn hẳn ở gần mặt ngoài. Thử lấy $\ell = \qty{1}{mm}$. Khi đó $t = (\qty{6.957e8}{m})^2 / (\qty{1e-3}{m} \times \const{c}) = \qty{1.6e12}{s}$, tức 50 000 năm. Cộng cẩn thận qua các lớp của mô hình thì được khoảng 170 000 năm [@mitalas1992]. Năng lượng rời bề mặt hôm nay đã sinh ra từ trước khi có những nông trại đầu tiên trên Trái Đất. Chỉ riêng chặng cuối, từ bề mặt đến chúng ta, mất 8,3 phút.

## Neutrino từ lõi

Mỗi hạt nhân heli do nhiệt hạch tạo ra cho hai neutrino, @sec:str-fusion. Neutrino hầu như không tương tác với vật chất. Nó rời Mặt Trời với tốc độ gần bằng tốc độ ánh sáng, khoảng hai giây sau khi sinh ra. Vì thế **neutrino Mặt Trời** cho ta hình ảnh của lõi đúng như lúc này.

::: example ex:str-neutrinos (Neutrino xuyên qua móng tay)
Mỗi giây có bao nhiêu neutrino từ Mặt Trời đi qua móng tay rộng $\qty{1}{cm^2}$? Trung bình mỗi hạt nhân heli để lại trong Mặt Trời $\qty{26.2}{MeV} = \qty{4.20e-12}{J}$ dưới dạng nhiệt và ánh sáng, còn hai neutrino mang đi phần còn lại.

Mỗi giây Mặt Trời tạo ra $\qty{3.828e26}{W} / \qty{4.20e-12}{J} = \qty{9.1e37}{s^-1}$ hạt nhân heli, và số neutrino gấp đôi. Ở khoảng cách $\qty{1}{au}$, chúng trải đều trên mặt cầu, nên số neutrino đi qua mỗi mét vuông trong mỗi giây là
$$ \Phi = \frac{2 L_\odot}{4\pi d^2 E} = \frac{2 \times \qty{3.828e26}{W}}{4\pi \times (\qty{1.496e11}{m})^2 \times \qty{4.20e-12}{J}} = \qty{6.5e14}{m^-2 s^-1} . $$
Tức là $\qty{6.5e10}{cm^-2 s^-1}$, khoảng 65 tỉ neutrino đi qua móng tay mỗi giây, cả ngày lẫn đêm. Ban đêm, chúng xuyên qua Trái Đất từ dưới lên.
:::

Mô hình cho cùng tổng thông lượng $\qty{6.5e10}{cm^-2 s^-1}$, và còn cho năng lượng của neutrino từ mỗi phản ứng, @fig:str-nu-spectrum. Phần lớn neutrino đến từ bước đầu của chuỗi proton-proton và có năng lượng dưới $\qty{0.42}{MeV}$. Nhánh hiếm qua bo-8 tạo ra chưa tới một phần mười nghìn số neutrino, nhưng chúng đạt tới $\qty{15}{MeV}$ và dễ phát hiện nhất.

::: figure fig:str-nu-spectrum {fig=a1-07-nu-spectrum width=1}
Phổ dự đoán của neutrino Mặt Trời ở Trái Đất, theo từng phản ứng tạo ra chúng [@bahcall1997; @winter2006; @vinyoles2017]. Berili-7 và pep cho các vạch, mỗi vạch chỉ có một năng lượng, nên được vẽ thành thanh có chiều cao bằng thông lượng tính theo $\mathrm{cm^{-2}\,s^{-1}}$. Các mũi tên phía trên cho biết dải năng lượng mà mỗi loại máy dò thấy được.
:::

## Những neutrino bị thiếu

Muốn bắt được neutrino, cần bia rất lớn. Vào những năm 1960, Raymond Davis đặt khoảng 600 tấn dung dịch tẩy rửa giàu clo xuống độ sâu 1500 mét trong mỏ vàng Homestake ở Nam Dakota. Thỉnh thoảng một neutrino biến một nguyên tử clo-37 thành agon-37. Cứ khoảng hai tháng, Davis lại gom agon ra và đếm từng nguyên tử trong số ít ỏi nguyên tử ấy. Clo chỉ thấy neutrino có năng lượng trên $\qty{0.814}{MeV}$, chủ yếu là neutrino của bo-8 và berili-7. Trong hơn hai mươi năm kể từ 1970, Homestake chỉ đo được một phần ba tốc độ dự đoán [@cleveland1998].

Suốt ba mươi năm, đó là bài toán neutrino Mặt Trời. Hoặc mô hình Mặt Trời sai, hoặc có chuyện gì đó xảy ra với neutrino trên đường đi. Các máy dò về sau đều xác nhận sự thiếu hụt, @fig:str-nu-experiments. Gali thấy được cả neutrino của bước đầu, và đếm được hơn một nửa số dự đoán một chút [@altmann2005; @abdurashitov2009]. Kamiokande và Super-Kamiokande là những bể nước tinh khiết ở Nhật Bản. Chúng thấy neutrino của bo-8 đến từ hướng Mặt Trời, nhưng chỉ đếm được khoảng một nửa hoặc ít hơn [@fukuda1996; @hosaka2006].

::: figure fig:str-nu-experiments {fig=a1-07-nu-experiments width=1}
Số neutrino đo được, tính theo phần của dự đoán từ mô hình B16-GS98 [@vinyoles2017], kèm sai số của từng phép đo. Các dải xám cho biết sai số của dự đoán. Các máy dò neutrino electron thấy từ một phần ba đến hơn một nửa một chút. SNO tìm thấy đủ thông lượng nhờ phản ứng thấy được cả ba loại neutrino.
:::

Lời giải đến vào năm 2002 từ SNO, bể chứa 1000 tấn nước nặng trong một mỏ ở Canada. Neutrino có ba loại, và Mặt Trời chỉ tạo ra neutrino electron. Một phản ứng của SNO chỉ thấy neutrino electron, và nó tìm được một phần ba số neutrino bo-8 dự đoán. Một phản ứng khác thấy cả ba loại như nhau, và nó tìm được đủ thông lượng, bằng 0,93 dự đoán, nằm trong phạm vi sai số [@ahmad2002]. Vậy Mặt Trời tạo ra đúng số neutrino mà mô hình nói, và hai phần ba trong số đó đổi loại trên đường đến chúng ta. Neutrino chỉ đổi loại được nếu nó có khối lượng, nên đây cũng là một khám phá về hạt cơ bản. Davis và Masatoshi Koshiba của Kamiokande cùng nhận một nửa giải Nobel năm 2002. Takaaki Kajita của Super-Kamiokande và Arthur McDonald của SNO cùng nhận giải năm 2015.

::: check chk:str-interior
1. Vì sao áp suất trong ngôi sao phải tăng dần từ bề mặt vào tâm?
2. Một ngôi sao có khối lượng bằng Mặt Trời và bán kính bằng một nửa. Ước tính áp suất ở tâm của nó lớn hơn bao nhiêu lần?
3. Nếu bước đi của photon ngắn đi một nửa, thời gian để thoát khỏi Mặt Trời thay đổi thế nào?
4. Vì sao máy dò dùng clo không thấy neutrino nào từ bước đầu của chuỗi proton-proton?
5. Hai phép đo nào của SNO đã giải quyết bài toán neutrino Mặt Trời, và mỗi phép đo cho thấy điều gì?
:::
