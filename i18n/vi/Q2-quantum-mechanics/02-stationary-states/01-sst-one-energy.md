---
title: Trạng thái có một năng lượng
source: content/Q2-quantum-mechanics/02-stationary-states/01-sst-one-energy.md
source_hash: "8178c245"
translator: agent
reviewed_by: ""
---

Electron ở trạng thái thấp nhất của một hộp có động năng, thế mà ở nó không có gì thay đổi. Mục này cho thấy vì sao. Lí do chỉ là một dòng đại số, và phần còn lại của chương mọc lên từ dòng ấy.

## Từ một phương trình thành hai

Hãy tìm nghiệm của phương trình Schrödinger dưới dạng một tích. Một thừa số chỉ phụ thuộc vào vị trí, thừa số kia chỉ phụ thuộc vào thời gian. Q1 đã làm bước này ở Chương 13, và nó đáng để bạn tự tay làm lại một lần.

::: derivation der:sst-separate (Tích của vị trí và thời gian)
Thay $\Psi(x,t) = \psi(x)\,f(t)$ vào phương trình Schrödinger, với thế năng $U(x)$ không phụ thuộc thời gian:
$$ i\hbar\,\psi\,\frac{\mathrm{d}f}{\mathrm{d}t} = \left(-\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U\psi\right) f . $$
Chia cả hai vế cho $\psi f$:
$$ i\hbar\,\frac{1}{f}\,\frac{\mathrm{d}f}{\mathrm{d}t} = -\frac{\hbar^2}{2m}\,\frac{1}{\psi}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U . $$
Vế trái chỉ phụ thuộc vào $t$, vế phải chỉ phụ thuộc vào $x$. Cho thời gian thay đổi và giữ nguyên vị trí: vế phải không đổi, nên vế trái cũng không thể đổi. Vậy cả hai vế cùng bằng một hằng số. Nó có đơn vị của năng lượng, và ta gọi nó là $E$. Vế trái cho $\mathrm{d}f/\mathrm{d}t = -(iE/\hbar)f$, với nghiệm $f = e^{-iEt/\hbar}$. Vế phải cho phương trình của $\psi$.
:::

Phương trình cho vị trí là phương trình Schrödinger dừng,
$$ -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x)\,\psi = E\,\psi , $$ {#eq:sst-tise}
và trạng thái đầy đủ là
$$ \Psi(x,t) = \psi(x)\,e^{-iEt/\hbar} . $$ {#eq:sst-clock}

Ta viết $\Psi$ cho hàm sóng đầy đủ, và $\psi$ cho phần chỉ phụ thuộc vào vị trí của nó. Với một hạt không thể thoát ra, @eq:sst-tise chỉ có nghiệm chuẩn hoá được ở một số năng lượng nhất định.

## Một đồng hồ chung cho mọi chỗ

Thừa số $e^{-iEt/\hbar}$ làm gì? Hãy hình dung tại mỗi chỗ $x$ có một mũi tên, như trong @sec:wfn-two-slits. Thừa số này quay mũi tên đi một góc $-Et/\hbar$ và giữ nguyên độ dài của nó. Mọi mũi tên cùng quay, nhanh như nhau, giống kim của nhiều chiếc đồng hồ do cùng một bánh răng kéo. @fig:sst-clock vẽ các mũi tên ấy.

::: figure fig:sst-clock {fig=q2-02-clock width=1}
Trạng thái thấp nhất của một hộp ở ba thời điểm. Các mũi tên là giá trị của $\Psi$ tại chín chỗ, vẽ trong mặt phẳng phức với trục thực hướng lên trên. Trong một chu kì $h/E$, mỗi mũi tên quay một vòng theo chiều kim đồng hồ. Độ dài của nó không bao giờ thay đổi. Đường cong đứt nét cho biết độ dài của các mũi tên. Nó như nhau trong cả ba hình.
:::

Một vòng quay mất thời gian $h/E$. Với năng lượng $\qty{1}{eV}$, đó là $\qty{4.14}{fs}$. Bình phương của môđun không biết gì về chuyện quay:
$$ |\Psi(x,t)|^2 = |\psi(x)|^2\,|e^{-iEt/\hbar}|^2 = |\psi(x)|^2 . $$ {#eq:sst-still}
Vậy mật độ xác suất đứng yên. Không có gì tính từ nó mà thay đổi được theo thời gian: xác suất trong một khoảng cũng không, vị trí trung bình cũng không, độ lệch chuẩn cũng không. Vì thế trạng thái này được gọi là trạng thái dừng.

Bản thân sự quay thì không thấy được, vì đó là một pha chung cho mọi chỗ. Ngay cả tốc độ quay cũng không có ý nghĩa cố định. Hãy nâng đáy của thế năng ở mọi nơi lên cùng một lượng $U_0$. Khi đó @eq:sst-tise vẫn có các nghiệm $\psi$ như cũ, còn mỗi năng lượng tăng thêm $U_0$. Mọi đồng hồ bây giờ quay nhanh hơn, và không thí nghiệm nào thấy có gì khác. Chỉ khi so sánh hai đồng hồ với nhau thì mới có thể thấy được điều gì đó. Hãy nhớ điều này cho đến @sec:sst-motion.

## Đứng yên, nhưng không nghỉ

Mật độ đứng yên nghe như hạt đang nằm nghỉ. Không phải vậy. Trong hộp, thế năng bằng không, nên toàn bộ năng lượng $E$ là động năng. Với một electron trong hộp $\qty{1}{nm}$, trạng thái thấp nhất có $E = \qty{0.376}{eV}$. Một quả bóng có khối lượng và năng lượng ấy sẽ chạy với tốc độ $\qty{3.6e5}{m/s}$.

Thế nhưng động lượng trung bình lại bằng không. Theo định lí Ehrenfest, nó bằng khối lượng nhân với tốc độ thay đổi của $\langle x \rangle$ (@sec:wfn-newton), mà $\langle x \rangle$ thì không thay đổi. Hai sự thật này không mâu thuẫn. Hàm sin trong hộp là tổng của một sóng đi sang phải và một sóng bằng như thế đi sang trái. Khi đo động lượng, ta thấy hạt đang đi sang phải hoặc đang đi sang trái, hai khả năng như nhau. Không có gì dồn lại ở bên nào.

## Năng lượng hoàn toàn xác định

Điều đặc biệt thứ hai của trạng thái này là năng lượng của nó. Trong @sec:wfn-momentum, động năng được tính theo một quy tắc: áp $-(\hbar^2/2m)\,\partial^2/\partial x^2$ lên $\Psi$, nhân với $\Psi^*$, rồi lấy tích phân. Với toàn bộ năng lượng, ta cộng thêm $U$:
$$ \langle E \rangle = \int_{-\infty}^{\infty} \Psi^*\left(-\frac{\hbar^2}{2m}\,\frac{\partial^2}{\partial x^2} + U\right)\Psi\,\mathrm{d}x . $$ {#eq:sst-mean-energy}

Trong một trạng thái dừng, theo @eq:sst-tise, dấu ngoặc cho $E$ nhân với $\Psi$. Vậy $\langle E \rangle = E\int|\Psi|^2\,\mathrm{d}x = E$. Áp dấu ngoặc hai lần, bạn được $E^2$ nhân với $\Psi$. Vậy trung bình của bình phương là $E^2$. Khi đó phương sai là
$$ (\Delta E)^2 = \langle E^2 \rangle - \langle E \rangle^2 = E^2 - E^2 = 0 . $$ {#eq:sst-sharp}
Không có độ tản mạn thì chỉ có thể có một kết quả. Lần đo năng lượng nào cũng cho $E$.

Vậy hai điều đặc biệt có chung một nguồn gốc. Trạng thái nào quay theo một đồng hồ thì có một năng lượng, và mật độ của nó đứng yên.

## Các trạng thái của hộp

Hộp là trường hợp đơn giản nhất. Cho $U = 0$ từ $x = 0$ đến $x = a$, và cho hai vách cao đến mức $\psi$ bằng không ở bên ngoài. Q1 đã giải @eq:sst-tise cho hộp này ở Chương 13. Giữa hai vách phải có đúng một số nguyên $n$ nửa bước sóng, như trên sợi dây (@sec:stw-string-modes):
$$ \psi_n(x) = \sqrt{\frac{2}{a}}\,\sin\frac{n\pi x}{a} , \qquad E_n = \frac{n^2\pi^2\hbar^2}{2ma^2} = \frac{n^2h^2}{8ma^2} , \qquad n = 1, 2, 3, \dots $$ {#eq:sst-box}
Q1 viết $L$ cho bề rộng. Ở đây ta viết $a$, cho hộp và cho mọi giếng. @fig:sst-box-levels vẽ bốn trạng thái đầu tiên cùng với năng lượng và đồng hồ của chúng.

::: figure fig:sst-box-levels {fig=q2-02-box-levels width=0.8}
Bốn trạng thái đầu tiên của một electron trong hộp $\qty{1}{nm}$. Mỗi đường cong là $\psi_n$, vẽ với đường số không đặt ở độ cao bằng năng lượng của nó. Mặt đồng hồ bên phải cho biết đồng hồ của trạng thái quay được bao nhiêu trong $\qty{0.5}{fs}$.
:::

::: example ex:sst-nanobox (Electron trong hộp một nanômét)
Cho $a = \qty{1.00}{nm}$ và $m_\mathrm{e} = \const{m_e}$. Tìm ba năng lượng đầu tiên và chu kì của đồng hồ chậm nhất.

@eq:sst-box cho
$$ E_1 = \frac{h^2}{8m_\mathrm{e}a^2} = \qty{6.02e-20}{J} , $$
tức là $\qty{0.376}{eV}$. Các năng lượng khác tăng theo $n^2$: $E_2 = 4E_1 = \qty{1.504}{eV}$ và $E_3 = 9E_1 = \qty{3.384}{eV}$. Đồng hồ của trạng thái thấp nhất cần
$$ \frac{h}{E_1} = \qty{1.10e-14}{s} $$
để quay một vòng, tức là $\qty{11.0}{fs}$. Đồng hồ của trạng thái thứ hai nhanh gấp bốn lần, và của trạng thái thứ ba nhanh gấp chín lần.
:::

## Giải một lần cho tất cả

Hộp $\qty{1}{nm}$ và một hộp bất kì khác chỉ khác nhau về cỡ. Bạn thấy điều này khi đo mọi độ dài bằng đơn vị $a$. Viết $x = a\xi$, trong đó $\xi$ là một số không có đơn vị, đi từ 0 đến 1. Mỗi lần lấy đạo hàm theo $x$ cho một thừa số $1/a$, và @eq:sst-tise trở thành
$$ -\frac{\mathrm{d}^2\psi}{\mathrm{d}\xi^2} + \frac{U}{\varepsilon_0}\,\psi = \frac{E}{\varepsilon_0}\,\psi , \qquad \varepsilon_0 = \frac{\hbar^2}{2ma^2} . $$ {#eq:sst-units}
Khối lượng, bề rộng và $\hbar$ bây giờ đều nằm trong một con số, năng lượng $\varepsilon_0$. Đó là đơn vị năng lượng tự nhiên của bài toán. Theo đơn vị này, mọi hộp có cùng các năng lượng $n^2\pi^2$, nên $E_1 = 9{,}87\,\varepsilon_0$. @tbl:sst-units cho ba hộp được giải bằng cùng một phép tính.

| Hạt | Bề rộng $a$ | Đơn vị $\varepsilon_0$ | Năng lượng thấp nhất $E_1$ |
|---|---|---|---|
| electron trong một lớp vài nguyên tử | $\qty{1}{nm}$ | $\qty{0.0381}{eV}$ | $\qty{0.376}{eV}$ |
| proton trong hạt nhân | $\qty{5}{fm}$ | $\qty{0.83}{MeV}$ | $\qty{8.2}{MeV}$ |
| hạt bụi $\qty{1e-15}{kg}$ | $\qty{1}{\micro m}$ | $\qty{3.5e-23}{eV}$ | $\qty{3.4e-22}{eV}$ |

: Đơn vị năng lượng tự nhiên của ba hộp. {#tbl:sst-units}

Chỉ cần nhìn qua bảng, bạn biết vật lí lượng tử đáng kể ở đâu. Năng lượng cỡ electronvôn thuộc về nguyên tử và ánh sáng. Năng lượng cỡ mêga electronvôn thuộc về hạt nhân. Với hạt bụi, đơn vị này nhỏ hơn rất nhiều so với mọi năng lượng mà thí nghiệm phân biệt được, và các mức của nó trông như một dải liền.

Bước này giúp ích với mỗi thế năng mới. Trước khi tính, hãy tìm độ dài $a$ của bài toán và tính $\hbar^2/(2ma^2)$. Rồi so các năng lượng khác với nó. Với một giếng có độ sâu $U_0$, con số $U_0/\varepsilon_0$ quyết định tất cả, như bạn sẽ thấy trong @sec:sst-finite-well.

::: check chk:sst-one-energy
1. Một electron ở một trạng thái dừng có $E = \qty{2.0}{eV}$. Đồng hồ của nó quay một vòng mất bao lâu? Nếu bạn đo vị trí của nhiều electron như thế ở những thời điểm khác nhau, bạn thấy gì về sự quay này?
2. Một hộp được làm hẹp đi một nửa. $E_1$ và chu kì của đồng hồ của nó thay đổi thế nào?
3. Một bạn nói: "Mật độ không chuyển động, vậy electron nằm nghỉ, và động năng của nó bằng không." Phần nào của câu này đúng?
:::
