---
title: Một sóng có bước sóng thay đổi chậm
source: content/Q2-quantum-mechanics/12-variational-and-wkb/05-vwk-wkb.md
source_hash: "25b6e1de"
translator: agent
reviewed_by: ""
---

Một lời đoán có một số tự do rất hợp cho một trạng thái cơ bản. Với mức thứ 30 thì nó thật vất vả. Với những trạng thái như thế có một con đường khác, và con đường ấy càng *tốt hơn* khi số thứ tự càng lớn. Ở Chương 2, bạn đã phác bằng tay các sóng của một cái giếng rộng: ngắn ở nơi giếng sâu, cao ở nơi hạt đi chậm (@sec:sst-shape). Bây giờ bạn biến bức phác ấy thành một công thức.

## Pha cộng dồn

Ở nơi thế năng không đổi, một hạt có động lượng $p$ mang sóng $e^{ikx}$ với $k = p/\hbar$. Trên đoạn đường $\Delta x$, pha của nó tăng thêm $k\,\Delta x$. Bây giờ hãy để thế năng thay đổi chậm. Ở mỗi chỗ, hạt có động lượng riêng của chỗ ấy
$$ p(x) = \sqrt{2m\,\bigl(E - U(x)\bigr)} . $$ {#eq:vwk-momentum}
Hãy cắt con đường thành những lát mỏng, như bạn đã làm với cái đuôi trong một rào thế (@eq:tnl-gamow). Trong mỗi lát, pha tăng thêm $p\,\Delta x/\hbar$. Vậy toàn bộ pha là một tích phân, tức diện tích dưới đường cong $p(x)$, chia cho $\hbar$.

Độ cao của sóng suy ra từ dòng. Mật độ nhân với tốc độ phải bằng nhau ở mọi nơi, nếu không các hạt sẽ dồn đống lại. Vậy mật độ đi theo $1/p$, và biên độ đi theo $1/\sqrt{p}$ (@eq:sst-slow). Gộp cả hai lại, ta được
$$ \psi(x) \approx \frac{C}{\sqrt{p(x)}}\,\exp\left(\pm\frac{i}{\hbar}\int_{x_0}^{x}p(x')\,\mathrm{d}x'\right) . $$ {#eq:vwk-wkb}
Đây là **phép gần đúng WKB**. Ba chữ cái chỉ Wentzel, Kramers và Brillouin, những người đã tìm ra nó năm 1926. Dấu cộng là sóng đi sang phải, dấu trừ là sóng đi sang trái. Điểm bắt đầu $x_0$ của tích phân thì tuỳ bạn chọn.

::: figure fig:vwk-ramp {fig=q2-12-ramp width=1}
Một electron có $\qty{10}{eV}$ chạy lên một con dốc. (a) Thế năng. (b) Phần thực của sóng. Sóng dài ra và cao lên. Các đường đứt nét cho thấy độ cao $C/\sqrt{p}$. Sóng chính xác và @eq:vwk-wkb khác nhau ít hơn cả bề dày của nét vẽ.
:::

::: example ex:vwk-ramp (Lên một con dốc thoai thoải)
Một electron có $E = \qty{10}{eV}$ đến từ bên trái. Trên một đoạn $\qty{5}{nm}$, thế năng tăng đều từ 0 đến $\qty{6}{eV}$. Trên con dốc có bao nhiêu bước sóng, và sóng thay đổi ra sao?

*Pha.* Với electron, $p/\hbar = \qty{5.123}{nm^{-1}} \times \sqrt{E - U}$, trong đó $E - U$ tính bằng electronvôn. Trên con dốc, $E - U$ giảm từ 10 xuống 4, mỗi nanômét giảm $\qty{1.2}{eV}$. Tích phân của căn bậc hai cho
$$ \frac1\hbar\int p\,\mathrm{d}x = 5.123 \times \frac23 \times \frac{10^{3/2} - 4^{3/2}}{1.2} = 67.2 . $$
Như vậy là $67{,}2/2\pi = 10{,}7$ bước sóng.

*Độ dài.* Bước sóng tăng từ $\qty{0.388}{nm}$ đến $\qty{0.613}{nm}$.

*Độ cao.* Mật độ được nhân với $\sqrt{10/4} = 1{,}58$, và biên độ được nhân với căn của số ấy, tức 1,26.

*Đọc kết quả.* Bạn tìm ra tất cả những điều này bằng một tích phân. Không phải giải phương trình nào.
:::

## Công thức đến từ đâu?

::: derivation der:vwk-wkb (Điều bị bỏ qua)
*Tách ra.* Viết sóng dưới dạng $\psi = A(x)\,e^{i\varphi(x)}$, với biên độ thực và pha thực. Lấy đạo hàm hai lần:
$$ \psi'' = \bigl[A'' - A\,\varphi'^2 + i\,(2A'\varphi' + A\varphi'')\bigr]\,e^{i\varphi} . $$

*So sánh.* Phương trình Schrödinger đòi hỏi $\psi'' = -\dfrac{p^2}{\hbar^2}\psi$. Vậy phần ảo phải bằng không, và phần thực phải cho $-Ap^2/\hbar^2$.

*Phần ảo.* Nhân $2A'\varphi' + A\varphi'' = 0$ với $A$. Vế trái trở thành đạo hàm của $A^2\varphi'$. Vậy $A^2\varphi'$ là hằng số. Đó chính là dòng.

*Phần thực.* $A'' - A\varphi'^2 = -Ap^2/\hbar^2$. Nếu biên độ thay đổi chậm thì $A''$ nhỏ. Bỏ nó đi, và $\varphi' = p/\hbar$. Pha là tích phân của $p/\hbar$, và $A \propto 1/\sqrt{p}$.
:::

Vậy chỉ một số hạng bị bỏ qua, đó là độ cong của biên độ. Khi nào ta được phép làm thế? Biên độ thay đổi cùng với bước sóng. Vậy quy tắc phải là: trên quãng đường của một sóng, bước sóng chỉ thay đổi ít. Viết bằng số:
$$ \frac{1}{2\pi}\left|\frac{\mathrm{d}\lambda}{\mathrm{d}x}\right| \ll 1 . $$ {#eq:vwk-slow}
Trên con dốc của ví dụ, vế trái là 0,004 ở chân dốc và 0,015 ở đỉnh dốc. Cả hai đều nhỏ, và công thức tốt.

Điều đáng kể không phải là con dốc cao bao nhiêu, mà là nó dốc đến đâu. Một bậc cao $\qty{6}{eV}$ dựng đứng ngay tức khắc sẽ hắt lại 5 phần trăm số electron, dù chúng có đủ năng lượng (@eq:tnl-step-rt). Một lời giải bằng máy tính cho biết một con dốc cao như thế làm được gì. Nếu nó dài $\qty{1}{nm}$, khoảng 4 trong 10 000 electron quay lại. Với $\qty{5}{nm}$, con số ấy là 2 trong 100 000. Trong sóng WKB hoàn toàn không có phản xạ. Một thay đổi chậm không làm gì quay đầu cả.

Bạn biết điều này từ những sóng khác. Loa của một chiếc kèn trumpet mở rộng dần dần, nên âm thanh thoát ra được. Một cái ống kết thúc đột ngột thì hắt phần lớn âm thanh trở lại.

## Nơi nó hỏng

Gần một điểm quay lui, hạt chậm lại. Ở đó $p$ tiến về không, bước sóng dài ra vượt mọi giới hạn, và biên độ $1/\sqrt{p}$ cũng thế. Điều kiện @eq:vwk-slow không được thoả mãn, dù con dốc thoai thoải đến đâu.

Bên kia điểm quay lui, động năng âm, và $p$ là số ảo. Viết $p = i\hbar\kappa$ với $\kappa(x)$ của Chương 3. Cũng các bước như trên bây giờ cho một cái đuôi thay cho một sóng:
$$ \psi(x) \approx \frac{D}{\sqrt{\kappa(x)}}\,\exp\left(-\int_{x_2}^{x}\kappa(x')\,\mathrm{d}x'\right) . $$ {#eq:vwk-tail}
Hàm mũ chính là hàm của Chương 3. Điều mới là thừa số $1/\sqrt{\kappa}$ đứng trước. Nó sẽ có vai trò trong @sec:vwk-tunnel.

::: figure fig:vwk-turning {fig=q2-12-turning width=1}
Một sóng chạy lên một sườn dốc đều và quay lại ở $x_2$. Đen: sóng chính xác. Đỏ và đứt nét: sóng WKB ở bên trái và đuôi WKB ở bên phải. Cả hai đều tốt khi ở xa, và cả hai đều tăng không giới hạn ở điểm quay lui. Vạch ngang cho thấy độ dài $\ell$ của @eq:vwk-soft-length.
:::

@fig:vwk-turning vẽ cả hai mảnh cùng với sóng chính xác. Sự thất bại thì ồn ào, nhưng chỉ ở một chỗ. Cách $x_2$ nửa bước sóng, ta khó phân biệt được các đường cong. Vậy các mảnh đều ổn, chỉ thiếu cây cầu nối chúng. Mục kế tiếp sẽ dựng cây cầu ấy.

::: check chk:vwk-wkb
1. Một electron chạy qua một thung lũng nông. Trong thung lũng, động năng của nó lớn gấp bốn lần ở bên ngoài. Bước sóng và mật độ ở đó thay đổi thế nào?
2. Một viên bi lăn trong một cái bát rộng. Bước sóng của nó khoảng $10^{-32}\ \unit{m}$. @eq:vwk-slow nói gì về cái bát?
3. Vì sao trong @eq:vwk-wkb không có sóng phản xạ, dù thế năng thay đổi?
:::
