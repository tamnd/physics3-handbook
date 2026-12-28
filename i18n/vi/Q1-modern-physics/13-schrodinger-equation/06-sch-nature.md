---
title: "Hộp thế trong tự nhiên: chất màu và chấm lượng tử"
source: content/Q1-modern-physics/13-schrodinger-equation/06-sch-nature.md
source_hash: "bd2630a7"
translator: agent
reviewed_by: ""
---

Hộp thế của Mục 4 cho một electron trong $\qty{1}{nm}$ một bước nhảy trong vùng hồng ngoại. Chất màu hấp thụ ánh sáng nhìn thấy, và các hạt nhỏ ở @fig:sch-opening cũng vậy. Mục này tìm bước còn thiếu, nhiều electron trong cùng một hộp, rồi đem hộp thế so với màu sắc đo được. Mô hình đúng tốt với một họ chất màu, sai với cà rốt, và nắm được xu hướng của các hạt nhỏ nhưng không ra đúng con số.

## Nhiều electron trong một hộp

Một hộp có thể chứa nhiều electron. Chúng không dồn hết xuống mức thấp nhất. Theo nguyên lí loại trừ Pauli, mỗi mức của hộp chứa nhiều nhất hai electron, mỗi electron một chiều spin của Chương 10 (@sec:stg-spin). Q2 và C1 giải thích quy tắc này. Ở đây ta chỉ dùng nó. Ở trạng thái thấp nhất của phân tử, $N$ electron lấp đầy $N/2$ mức thấp nhất, mỗi mức hai electron, với $N$ chẵn. Các electron của một kim loại cũng lấp các mức của một hộp to bằng cả miếng kim loại theo cách ấy, từ đáy lên tới một mức trên cùng. Đó là biển electron của @sec:pho-einstein-equation, mà mặt trên nằm thấp hơn bên ngoài đúng một công thoát.

Ánh sáng yếu nhất mà phân tử hấp thụ nâng một electron từ mức đầy trên cùng, $n = N/2$, lên mức trống thấp nhất, $n = N/2 + 1$. Theo @eq:sch-box-energy, bước nhảy là
$$
\Delta E = \frac{h^2}{8mL^2}\left[\left(\frac{N}{2} + 1\right)^2 - \left(\frac{N}{2}\right)^2\right] = \frac{h^2(N + 1)}{8mL^2}, \qquad \lambda = \frac{8mcL^2}{h(N + 1)}.
$$ {#eq:sch-dye}
Phân tử dài hơn thì có hộp dài hơn và nhiều electron hơn. Thừa số $L^2$ tăng nhanh hơn $N + 1$, nên phân tử dài hơn hấp thụ bước sóng dài hơn.

## Chất màu xianin

Trong một chất màu xianin, một chuỗi nguyên tử cacbon nối hai nguyên tử nitơ. Dọc theo chuỗi, các liên kết lần lượt là đơn và đôi, nhưng các liên kết đôi có thể nằm ở hai chỗ, lệch nhau một liên kết, và cả hai cách vẽ đều đúng như nhau. Vì thế mọi liên kết của chuỗi đều giống nhau. Một số electron của chuỗi, các electron π, không gắn với một liên kết nào mà chạy dọc cả chuỗi. Năm 1949 Hans Kuhn coi chúng như những hạt tự do trong một hộp dài bằng chuỗi [@kuhn1949]. Đó là **mô hình electron tự do của chất màu**.

Kuhn lấy hộp dài bằng chuỗi gấp khúc giữa hai nguyên tử nitơ, cộng thêm một liên kết ở mỗi đầu. Mỗi nguyên tử cacbon của chuỗi góp một electron π, còn hai nguyên tử nitơ góp chung ba, ít hơn bốn một electron vì chất màu là một ion dương.

::: example ex:sch-cyanine (Một chất màu của Kuhn)
Một chất màu xianin của Kuhn có $N = 8$ electron π và một hộp gồm $8$ liên kết dài $\qty{0.139}{nm}$. Tìm bước sóng của dải hấp thụ thứ nhất.

Hộp dài $L = 8 \times \qty{0.139}{nm} = \qty{1.112}{nm}$, nên $E_1 = h^2/(8m_\mathrm{e}L^2) = \qty{0.304}{eV}$. Tám electron lấp các mức từ 1 đến 4, và bước nhảy từ 4 lên 5 cần $9E_1 = \qty{2.74}{eV}$. Theo @eq:sch-dye,
$$
\lambda = \frac{8m_\mathrm{e}cL^2}{h(N + 1)} = \frac{8 \times \qty{9.109e-31}{kg} \times \qty{2.998e8}{m/s} \times (\qty{1.112e-9}{m})^2}{\qty{6.626e-34}{J.s} \times 9} = \qty{453}{nm}.
$$
Brooker đo được dải ấy ở $\qty{445}{nm}$ [@kuhn1949]. Mô hình không có số nào được khớp mà chỉ lệch 2 phần trăm. Chất màu hấp thụ ánh sáng lam và trông có màu vàng.
:::

::: experiment xp:sch-kuhn-dyes (Các chất màu xianin, 1949 và 1978)
Kuhn so mô hình của mình với các dải của những chất màu mà Brooker đã đo trong thập niên 1940, và không cần khớp số nào, ông thấy chúng sai lệch chỉ vài phần trăm [@kuhn1949]. Bộ dữ liệu `cyanine-dyes` chứa một loạt bốn xianin đo về sau, mỗi nguyên tử nitơ mang hai nhóm metyl. Chuỗi của chúng có thêm $k = 0$, 1, 2 và 3 đơn vị $\mathrm{CH{=}CH}$, và $N = 2k + 6$. Các dải của chúng nằm ở $\qty{313}{nm}$, $\qty{416}{nm}$, $\qty{519}{nm}$ và $\qty{625}{nm}$, theo số liệu Klessinger thu thập và Autschbach liệt kê [@autschbach2007].
:::

Có thể lật ngược dữ liệu. Giải @eq:sch-dye theo chiều dài hộp, $L = \sqrt{\lambda h(N + 1)/(8mc)}$, rồi tìm cái hộp mà mỗi dải đo được đòi hỏi, @fig:sch-dyes (a). Bốn chiều dài là $\qty{0.815}{nm}$, $\qty{1.066}{nm}$, $\qty{1.316}{nm}$ và $\qty{1.570}{nm}$. Chúng nằm trên một đường thẳng, sai lệch không quá $\qty{0.002}{nm}$, với độ dốc $\qty{0.251}{nm}$ cho mỗi đơn vị $\mathrm{CH{=}CH}$. Một đơn vị của chuỗi gấp khúc là hai liên kết dài khoảng $\qty{0.144}{nm}$ hợp với nhau góc $120^\circ$, nên nó thêm $\qty{0.144}{nm} \times \sqrt{3} = \qty{0.249}{nm}$ vào chiều dài. Hộp dài thêm đúng bằng phần chuỗi dài thêm, sai lệch 1 phần trăm.

::: figure fig:sch-dyes {fig=q1-13-dyes width=1}
Hai họ chất màu so với hộp thế. (a) Các xianin của @xp:sch-kuhn-dyes: chiều dài hộp mà mỗi dải đo được đòi hỏi theo @eq:sch-dye, theo số $k$ đơn vị $\mathrm{CH{=}CH}$ thêm vào [@autschbach2007]. Đường khớp có độ dốc $\qty{0.251}{nm}$. (b) Các polyen trong bảng của Kuhn, đo trong hexan, theo số liên kết đôi (các chấm) [@kuhn1949]. Đường đứt là hộp với mọi liên kết như nhau; ở 11 liên kết đôi, tức β-caroten, nó cho $\qty{1497}{nm}$, còn kết quả đo là $\qty{451}{nm}$.
:::

## Cà rốt: nơi hộp thế thất bại

β-caroten, chất màu của cà rốt, có một chuỗi 22 nguyên tử cacbon với 11 liên kết đôi, nên có 22 electron π. Hộp của Kuhn cho nó trải dài cả chuỗi cộng thêm một liên kết ở mỗi đầu, tức 23 liên kết dài trung bình $\qty{0.1405}{nm}$, nên $L = \qty{3.23}{nm}$. Theo @eq:sch-dye, nó phải hấp thụ ở $\qty{1497}{nm}$, trong vùng hồng ngoại. Dải đo được nằm ở $\qty{451}{nm}$ [@kuhn1949]. Hộp thế sai hơn ba lần. Muốn cho $\qty{451}{nm}$, hộp phải dài $\qty{1.77}{nm}$, cỡ một nửa chuỗi.

Chỗ khác với các xianin nằm ở các liên kết. Trong β-caroten, các liên kết đôi không dời chỗ được: dời chúng đi sẽ để lại điện tích ở hai đầu. Vì thế chuỗi giữ các liên kết đôi ngắn $\qty{0.135}{nm}$ và các liên kết đơn dài $\qty{0.146}{nm}$. Thế năng dọc chuỗi khi đó lên xuống theo từng cặp liên kết. Một sóng có chu kì khớp với các gợn này bị tách thành hai mức, và một khe mở ra giữa mức đầy trên cùng và mức trống thấp nhất. Kuhn thêm một thế năng hình sin với biên độ khoảng $\qty{2}{eV}$, và dải của cả tám polyen trong bảng của ông đều lệch không quá 9 phần trăm. Khe vẫn mở khi chuỗi dài ra. Vì thế dải của các polyen dài dịch chuyển ngày càng chậm, từ $\qty{451}{nm}$ ở 11 liên kết đôi tới $\qty{504}{nm}$ ở 15, @fig:sch-dyes (b). Dải của các xianin thì cứ tiếp tục dịch về phía đỏ.

## Chấm lượng tử

Một hạt bán dẫn cỡ vài nanômét là một hộp cho các electron bên trong nó. Một hạt như vậy gọi là **chấm lượng tử**. Trong một tinh thể cađimi selenua lớn, ánh sáng có năng lượng lớn hơn độ rộng vùng cấm $\qty{1.74}{eV}$ nâng một electron lên vùng trống và để lại một lỗ trống [@madelung2004]. Bờ hấp thụ nằm ở $\qty{713}{nm}$, và mọi màu nhìn thấy đều bị hấp thụ. Vì thế tinh thể trông gần như đen.

Trong một chấm, electron và lỗ trống đều bị giữ trong một hộp cỡ hạt. Mỗi hạt tải nhận thêm một năng lượng giam giữ tăng theo $1/D^2$, với $D$ là đường kính. Bên trong tinh thể, chúng chuyển động như thể khối lượng của chúng là $0{,}13\,m_\mathrm{e}$ và $0{,}45\,m_\mathrm{e}$, và khối lượng nhỏ làm năng lượng giam giữ lớn [@madelung2004]. Vì thế đỉnh hấp thụ thứ nhất nằm trên độ rộng vùng cấm một lượng tăng dần khi chấm nhỏ đi.

::: experiment xp:sch-yu-dots (Yu và cộng sự, 2003)
William Yu, Xiaogang Peng và cộng sự chế tạo các chấm cađimi selenua với nhiều kích thước, đo đường kính của từng loại dưới kính hiển vi điện tử, và ghi đỉnh hấp thụ thứ nhất của nó [@yu2003]. Họ khớp một đa thức bậc bốn cho $D$ tính bằng nanômét theo bước sóng đỉnh $\lambda$ tính bằng nanômét:
$$
D = 1.6122 \times 10^{-9}\lambda^4 - 2.6575 \times 10^{-6}\lambda^3 + 1.6242 \times 10^{-3}\lambda^2 - 0.4277\,\lambda + 41.57.
$$ {#eq:sch-yu}
Bộ dữ liệu `yu2003-cdse` chứa các hệ số và giá trị của đường khớp từ $\qty{470}{nm}$ đến $\qty{640}{nm}$.
:::

::: example ex:sch-dot-550 (Một chấm cho ánh sáng lục)
Chấm cađimi selenua đường kính bao nhiêu thì có đỉnh hấp thụ thứ nhất ở $\qty{550}{nm}$? Đỉnh ấy nằm trên độ rộng vùng cấm bao nhiêu?

@eq:sch-yu với $\lambda = 550$ cho $D = \qty{3.04}{nm}$. Photon ở đỉnh mang $hc/\lambda = \qty{2.254}{eV}$, cao hơn độ rộng vùng cấm $\qty{1.74}{eV}$ một lượng $\qty{0.514}{eV}$. Một chấm $\qty{2.10}{nm}$ có đỉnh ở $\qty{470}{nm}$, cao hơn vùng cấm $\qty{0.898}{eV}$, còn một chấm $\qty{6.23}{nm}$ có đỉnh ở $\qty{630}{nm}$, cao hơn $\qty{0.228}{eV}$.
:::

Hộp thế dự đoán rằng năng lượng trên vùng cấm tăng theo $1/D^2$. Từ $\qty{6.23}{nm}$ xuống $\qty{2.10}{nm}$, đường kính nhỏ đi 3,0 lần, nên hộp thế đòi năng lượng tăng 8,8 lần. Năng lượng đo được chỉ tăng 3,9 lần, gần như theo $D^{-1{,}26}$. Một mô hình của Brus đặt electron và lỗ trống vào một quả cầu có tường vô hạn, với khối lượng nhỏ của chúng và lực hút Coulomb giữa chúng [@brus1984]. Nó cho $\qty{605}{nm}$ với chấm $\qty{6.2}{nm}$, gần kết quả đo $\qty{630}{nm}$. Với chấm $\qty{2.1}{nm}$, nó cho $\qty{254}{nm}$, xa kết quả đo $\qty{470}{nm}$, @fig:sch-dot-fit.

::: figure fig:sch-dot-fit {fig=q1-13-dot-fit width=0.8 interactive=sch-dot}
Đỉnh hấp thụ thứ nhất của các chấm cađimi selenua theo đường kính. Nét liền: đường khớp của Yu và cộng sự với các chấm đo được, @eq:sch-yu [@yu2003]. Nét đứt: mô hình quả cầu của Brus với các khối lượng $0{,}13\,m_\mathrm{e}$ và $0{,}45\,m_\mathrm{e}$ và lực hút Coulomb [@brus1984]. Nét chấm: bờ hấp thụ của tinh thể lớn, $\qty{713}{nm}$. Mô hình nắm được xu hướng nhưng trượt ở các chấm nhỏ.
:::

Mô hình trượt vì ba lẽ. Tường của một chấm thật là hữu hạn, và các chấm nhỏ, với các mức cao nhất, rò ra nhiều nhất. Khối lượng của electron và lỗ trống tăng theo năng lượng của chúng, nên khối lượng nhỏ phóng đại sự giam giữ trong các chấm nhỏ. Và một chấm $\qty{2}{nm}$ chứa chưa tới hai trăm nguyên tử, nên hình ảnh một tinh thể có vùng năng lượng chỉ là gần đúng thô. Cả ba điều đều làm dịu sự tăng dốc theo $1/D^2$. Hộp thế vẫn đúng ở điểm chính: chấm nhỏ hơn thì hấp thụ và phát sáng ở bước sóng ngắn hơn, và kích thước của chấm quyết định màu của nó.

::: check chk:sch-nature
1. Một hộp chứa 6 electron. Bước nhảy yếu nhất là giữa hai mức nào?
2. Vì sao mô hình electron tự do đúng với các xianin mà sai với β-caroten?
3. Một chấm cađimi selenua lớn lên từ $\qty{3}{nm}$ tới $\qty{5}{nm}$. Màu của nó dịch về phía đỏ hay phía lam?
:::
