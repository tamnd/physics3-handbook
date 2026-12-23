---
title: Các ion giống hiđrô và giới hạn của mẫu
source: content/Q1-modern-physics/08-bohr-model/06-bhr-limits.md
source_hash: "b8ae7dc9"
translator: agent
reviewed_by: ""
---

Công thức của Bohr có chỗ cho một electron và một hạt nhân, với điện tích bất kì và khối lượng bất kì. Tự nhiên cho ta nhiều cặp như thế: các ion đã mất hết electron chỉ còn lại một, và các nguyên tử có muon thay cho electron. Chúng cho biết mẫu đi được bao xa. Heli, chỉ thêm một electron, cho thấy mẫu dừng lại ở đâu.

## Một electron và hạt nhân có điện tích Ze

Xét hạt nhân có điện tích $Ze$ và một electron. Lực Coulomb ở Mục 2 tăng lên $Z$ lần, nên mỗi $e^2$ trong phép suy luận trở thành $Ze^2$. Với khối lượng rút gọn ở Mục 4, bán kính và năng lượng của các quỹ đạo là
$$
r_n = \frac{n^2}{Z}\,\frac{m_\mathrm{e}}{\mu}\,a_0, \qquad E_n = -Z^2\,\frac{\mu}{m_\mathrm{e}}\,\frac{hcR_\infty}{n^2}.
$$ {#eq:bhr-ions}
Với $Z = 1$, đây là các quỹ đạo của hiđrô. Ion He⁺ có $Z = 2$, còn Li²⁺ có $Z = 3$. Quỹ đạo của chúng nhỏ hơn hai và ba lần, và các mức của chúng thấp hơn bốn và chín lần, @fig:bhr-ions.

::: figure fig:bhr-ions {fig=q1-08-ions width=1}
Các mức $n = 1$ đến 5 của hiđrô, He⁺ và Li²⁺ theo @eq:bhr-ions. Đường đứt nét ở $\qty{-13.6}{eV}$ gặp mức $n = 1$ của H, mức $n = 2$ của He⁺ và mức $n = 3$ của Li²⁺.
:::

Mức $n = Z$ của mỗi ion nằm gần mức cơ bản của hiđrô. Mục 4 đã gặp điều này ở các vạch Pickering, khi cứ cách một vạch của He⁺ lại có một vạch rơi gần một vạch Balmer.

Mức sâu nhất cho năng lượng giải phóng electron cuối cùng. Khối lượng hạt nhân liti 7 bằng khối lượng nguyên tử theo AME2020 trừ đi ba electron, tức $12786\,m_\mathrm{e}$ [@wang2021]. Khi đó @eq:bhr-ions cho $\qty{54.4153}{eV}$ với He⁺ và $\qty{122.4417}{eV}$ với Li²⁺. Các giá trị NIST là $\qty{54.4178}{eV}$ và $\qty{122.4544}{eV}$ [@kramida2026]. Vậy năng lượng của Bohr thấp hơn 4,5 và 10,4 phần $10^5$; với hiđrô là 1,08 phần $10^5$ (@ex:bhr-ionization-mu). Chia mỗi khoảng chênh cho $Z^2$, ta được 1,08; 1,13 và 1,15 phần $10^5$. Tỉ lệ sai số tăng theo $Z^2$.

## Hằng số cấu trúc tinh tế

Tốc độ trên quỹ đạo $n$ cũng tăng theo điện tích. Mỗi $e^2$ trong @eq:bhr-speed trở thành $Ze^2$, nên $v_n = Z\alpha c/n$, trong đó
$$
\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} = \const{alpha} \approx \frac{1}{137.036}.
$$ {#eq:bhr-alpha}
Con số thuần tuý này là **hằng số cấu trúc tinh tế**. Nó không có đơn vị, nên có cùng giá trị trong mọi hệ đơn vị. Sommerfeld đặt tên cho nó năm 1916 [@sommerfeld1916]. Ông cho quỹ đạo là elip và thêm thuyết tương đối vào. Khi đó năng lượng dịch đi một tỉ lệ cỡ $(Z\alpha)^2$, và độ dịch phụ thuộc vào hình dạng quỹ đạo. Điều đó tách mỗi vạch thành các thành phần nằm sát nhau ở Mục 5.

Với trạng thái cơ bản, phần tương đối tính là $(Z\alpha)^2/4$, bằng $1{,}33 \times 10^{-5}$ khi $Z = 1$. Giá trị này gần với các khoảng chênh từ 1,08 đến 1,15 phần $10^5$ sau khi chia cho $Z^2$ ở trên, và cùng dấu với chúng. Phần lớn phần còn lại đến từ điện động lực học lượng tử, hiệu ứng mà Lamb đo năm 1947 [@lamb1947].

Với các hạt nhân nặng, hiệu chỉnh này không còn nhỏ. Hạt nhân urani có một electron có $Z\alpha = 0{,}671$, nên electron trên quỹ đạo thứ nhất của Bohr sẽ chuyển động với hai phần ba tốc độ ánh sáng. Hệ số Lorentz của nó là 1,35 (Chương 2). Cơ học Newton không còn đúng ở đó, và công thức của Bohr cũng vậy.

## Giải thích định luật Moseley

Chương 5 dùng @eq:xry-bohr-levels như một điều cho sẵn để giải thích các vạch tia X của Moseley. Giờ nó suy ra từ @eq:bhr-ions với hạt nhân đứng yên. Electron rơi từ $n = 2$ vào một lỗ trống ở lớp $n = 1$ thấy hạt nhân bị che chắn bởi electron còn lại ở đó. Vì thế nó cảm nhận khoảng $(Z - 1)e$, và photon của nó có năng lượng $\frac{3}{4}hcR_\infty(Z - 1)^2 = \qty{10.204}{eV} \times (Z - 1)^2$. Đó là @eq:xry-moseley. Với đồng, công thức cho $\qty{8000}{eV}$, thấp hơn 0,51 phần trăm so với giá trị đo $\qty{8041}{eV}$ (@sec:xry-moseley). Sự che chắn không đúng bằng một điện tích. Hơn nữa, các electron bên trong của đồng chuyển động với khoảng $(Z - 1)\alpha c = 0{,}20c$, nên thuyết tương đối góp thêm phần của nó.

## Hiđrô muon

Muon có điện tích của electron và khối lượng gấp 207 lần. Khi liên kết với một proton, nó có khối lượng rút gọn $\mu = 185{,}841\,m_\mathrm{e}$ [@mohr2025]. Theo @eq:bhr-ions với $Z = 1$, mọi năng lượng tăng theo hệ số này và mọi bán kính giảm theo nó. Mức cơ bản nằm ở $\qty{-2528.5}{eV}$, và quỹ đạo thứ nhất có bán kính $\qty{284.7}{fm}$, @fig:bhr-muonic. Vạch Lyman-alpha của nó có năng lượng $\qty{1896.4}{eV}$, nên hiđrô muon phát ra tia X.

::: figure fig:bhr-muonic {fig=q1-08-muonic width=1}
Ba kích thước trên một trục logarit. Bán kính của proton [@mohr2025] nhỏ so với quỹ đạo thứ nhất của muon theo @eq:bhr-ions. Quỹ đạo đó lại nhỏ so với quỹ đạo thứ nhất của electron trong hiđrô.
:::

Mẫu Bohr cho các trạng thái $n = 2$ cùng một năng lượng, bất kể mômen động lượng của chúng. Laser của Pohl ở Mục 3 gây ra bước nhảy giữa hai trạng thái như thế của hiđrô muon [@pohl2010]. Vạch của nó ở $\qty{6.01}{\micro m}$, với năng lượng $\qty{0.206}{eV}$. Con số đó bằng $1{,}1 \times 10^{-4}$ năng lượng Lyman-alpha, chủ yếu do điện động lực học lượng tử, với một phần nhỏ do kích thước của proton. Mẫu Bohr không có chỗ cho nó.

## Heli: hai electron

Heli có hai electron, và bản thân các quy tắc của Bohr không xác định được quỹ đạo của chúng. Phỏng đoán đơn giản nhất theo tinh thần của Bohr đặt hai electron trên cùng một vòng tròn, ở hai phía đối diện của hạt nhân. Khi đó mỗi electron có $L = \hbar$.

::: example ex:bhr-helium-ring (Heli như một vòng hai electron)
Tìm năng lượng của vòng, và năng lượng cần để vòng mất một electron. So sánh với dữ liệu NIST.

Electron kia ở khoảng cách $2r$. Vì thế nó đẩy ra ngoài với một phần tư lực của một điện tích $e$ ở khoảng cách $r$. Mỗi electron cảm nhận điện tích $(2 - \frac{1}{4})e = 1{,}75e$. Khi đó mỗi electron chuyển động trên quỹ đạo $n = 1$ của @eq:bhr-ions với $Z = 1{,}75$ và hạt nhân đứng yên. Hai electron cùng có năng lượng $-2 \times 1{,}75^2 \times \qty{13.6057}{eV} = \qty{-83.33}{eV}$. Khi một electron rời đi, He⁺ còn lại ở trạng thái cơ bản tại $\qty{-54.42}{eV}$ [@kramida2026]. Vậy vòng cần $\qty{28.92}{eV}$ để mất electron thứ nhất.

NIST cho $\qty{24.587}{eV}$ với electron thứ nhất và $\qty{54.418}{eV}$ với electron thứ hai [@kramida2026]. Năng lượng toàn phần là $\qty{-79.01}{eV}$, và vòng liên kết mạnh hơn thực tế 5,5 phần trăm. Năng lượng ion hoá thứ nhất của nó cao hơn thực tế 18 phần trăm.
:::

Sai số lớn hơn nhiều so với ở hiđrô, @fig:bhr-helium. Hai electron đẩy nhau, và mẫu không có quy tắc cho những quỹ đạo như vậy. Các tiên đề của mẫu cũng cho tần số của mỗi vạch, nhưng không cho cường độ ánh sáng của nó.

::: figure fig:bhr-helium {fig=q1-08-helium width=1}
Trạng thái cơ bản của heli như một vòng hai electron (@ex:bhr-helium-ring) và theo các năng lượng ion hoá của NIST [@kramida2026]. Đường đứt nét là trạng thái cơ bản của He⁺, khi đã bớt một electron. Các mũi tên cho năng lượng ion hoá thứ nhất.
:::

## Trạng thái cơ bản và bước sang cơ học lượng tử

Ngay với hiđrô, mẫu cũng sai ở một tính chất. Nó cho trạng thái cơ bản mômen động lượng $\hbar$, từ một electron trên một vòng tròn phẳng. Trong cơ học lượng tử, trạng thái cơ bản hoàn toàn không có mômen động lượng quỹ đạo. Electron lấp đầy một đám mây tròn quanh proton, và từ tính của nó đến từ spin, mà Chương 10 sẽ gặp. Tập Q2 suy ra điều này từ phương trình Schrödinger.

Dù vậy, Bohr biết các quy tắc của mình phải đúng ở đâu. Mục 2 cho thấy ở $n$ lớn, ánh sáng của một bước nhảy có tần số của quỹ đạo cổ điển và các hoạ âm của nó. Bohr biến sự trùng khớp này thành một quy tắc để xây dựng lí thuyết mới, gọi là **nguyên lí tương ứng** [@bohr1920]. Một lí thuyết lượng tử phải cho lại kết quả của vật lí cổ điển trong giới hạn số lượng tử lớn. Nhờ nó Bohr ước lượng được bước nhảy nào sáng và bước nhảy nào không bao giờ xảy ra.

Mẫu để lại hai manh mối cho lí thuyết kế tiếp. Điều kiện $L = n\hbar$ là một sóng dừng của electron quanh quỹ đạo, ý tưởng của de Broglie ở Chương 11. Và các mức của @eq:bhr-ions chính là các năng lượng mà phương trình Schrödinger ở Chương 13 cho với hiđrô. Chỉ hình ảnh các quỹ đạo là mất đi.

::: check chk:bhr-limits
1. Tìm bước sóng của vạch Lyman-alpha của Li²⁺, từ $n = 2$ xuống $n = 1$.
2. Ở ion một electron nào thì electron trên quỹ đạo thứ nhất chuyển động với một phần mười tốc độ ánh sáng?
3. Vì sao vòng ở @ex:bhr-helium-ring dùng điện tích $1{,}75e$, mà không phải $2e$ hay $e$?
:::
