---
title: Khi electron chuyển động như quả bóng
source: content/Q2-quantum-mechanics/01-the-wave-function/08-wfn-newton.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Electron được mô tả bằng một sóng, còn quả bóng tennis thì chuyển động trên một quỹ đạo. Vậy mà quả bóng cũng làm từ electron và hạt nhân. Thế thì bằng cách nào đó, sóng phải biết các định luật Newton. Năm 1927, Paul Ehrenfest tìm ra cách ấy, trong một bài báo dài ba trang [@ehrenfest1927].

## Các định luật của trung bình

Hãy theo dõi vị trí trung bình $\langle x \rangle$ của một bó sóng theo thời gian, cùng với động lượng trung bình $\langle p \rangle$ của nó. Lực tác dụng lên hạt là $F = -\partial U/\partial x$. **Định lí Ehrenfest** phát biểu rằng
$$ \frac{\mathrm{d}\langle x \rangle}{\mathrm{d}t} = \frac{\langle p \rangle}{m} , \qquad \frac{\mathrm{d}\langle p \rangle}{\mathrm{d}t} = \langle F \rangle . $$ {#eq:wfn-ehrenfest}
Trông chúng giống các định luật Newton, với các trung bình thay cho các con số. Chúng được suy ra từ phương trình Schrödinger mà không cần phép gần đúng nào.

::: derivation der:wfn-ehrenfest (Các định luật của trung bình)
*Định luật thứ nhất.* Lấy đạo hàm của @eq:wfn-mean dưới dấu tích phân, và dùng sự cân đối @eq:wfn-continuity:
$$ \frac{\mathrm{d}\langle x \rangle}{\mathrm{d}t} = \int_{-\infty}^{\infty} x\,\frac{\partial |\Psi|^2}{\partial t}\,\mathrm{d}x = -\int_{-\infty}^{\infty} x\,\frac{\partial j}{\partial x}\,\mathrm{d}x = \int_{-\infty}^{\infty} j\,\mathrm{d}x . $$
Bước cuối là tích phân từng phần, và hai đầu không góp gì vì $j$ bằng không ở xa. Theo @eq:wfn-current, tích phân của $j$ bằng $\hbar/m$ nhân với phần ảo của $\int \Psi^*(\partial\Psi/\partial x)\,\mathrm{d}x$. Theo @eq:wfn-mean-p-operator, nó bằng $\langle p \rangle/m$.

*Định luật thứ hai.* Lấy đạo hàm của $\langle p \rangle = -i\hbar\int \Psi^*(\partial\Psi/\partial x)\,\mathrm{d}x$. Tích phân từng phần số hạng chứa $\partial^2\Psi/\partial t\,\partial x$, sao cho không còn đạo hàm nào đặt lên $\partial\Psi/\partial t$:
$$ \frac{\mathrm{d}\langle p \rangle}{\mathrm{d}t} = -i\hbar\int_{-\infty}^{\infty}\left(\frac{\partial \Psi^*}{\partial t}\frac{\partial \Psi}{\partial x} - \frac{\partial \Psi^*}{\partial x}\frac{\partial \Psi}{\partial t}\right)\mathrm{d}x . $$
Bây giờ thay phương trình Schrödinger @eq:wfn-schrodinger và liên hợp phức của nó vào. Các số hạng chứa $U$ cho
$$ \int_{-\infty}^{\infty} U\left(\Psi^*\frac{\partial \Psi}{\partial x} + \Psi\frac{\partial \Psi^*}{\partial x}\right)\mathrm{d}x = \int_{-\infty}^{\infty} U\,\frac{\partial |\Psi|^2}{\partial x}\,\mathrm{d}x = -\int_{-\infty}^{\infty} \frac{\partial U}{\partial x}\,|\Psi|^2\,\mathrm{d}x = \langle F \rangle . $$
Các số hạng chứa đạo hàm bậc hai gộp lại thành $-\hbar^2/(2m)$ nhân với đạo hàm của $|\partial\Psi/\partial x|^2$. Tích phân của nó là hiệu của các giá trị ở hai đầu, tức là bằng không.
:::

## Đây có phải là định luật II Newton không?

Gần như thế. Hãy nhìn kĩ vế phải. Đó là trung bình của lực trên toàn bó sóng. Một quả bóng ở vị trí $\langle x \rangle$ thì chịu lực tại đúng một chỗ ấy. Hai lực này bằng nhau nếu lực như nhau ở mọi nơi, hoặc nếu lực tăng đều theo $x$. Trong những trường hợp đó, lực ở nửa trái và nửa phải của bó sóng có trung bình bằng lực ở giữa. Vậy tâm của một bó sóng chuyển động đúng như một quả bóng trong ba trường hợp:

- không có lực, $U$ bằng phẳng;
- lực không đổi, $U$ là một dốc thẳng;
- lực của một lò xo, $U = \frac12m\omega^2x^2$.

Bó sóng rộng bao nhiêu, có hình dạng gì, đều không quan trọng. @fig:wfn-slope cho thấy trường hợp thứ hai. Bó sóng của một neutron đang rơi rộng ra không ngừng, còn tâm của nó đi theo quỹ đạo của một hòn đá.

::: figure fig:wfn-slope {fig=q2-01-slope width=0.8}
Một neutron được thả từ trạng thái nghỉ, tính cho một bó sóng có $\Delta x = \qty{0.2}{\micro m}$ lúc đầu. Đường cong là tâm $\langle x \rangle$ của bó sóng, và dải màu là $\langle x \rangle \pm \Delta x$. Các chấm là vị trí của một hòn đá được thả cùng lúc. Sau $\qty{0.1}{s}$, bó sóng đã rơi $\qty{49}{mm}$, và $\Delta x$ đã lớn đến $\qty{16}{mm}$.
:::

Neutron rơi như hòn đá là một sự thật đã được đo. Năm 1965, một nhóm ở Oak Ridge cho các neutron chậm bay qua một ống rỗng dài $\qty{180}{m}$. Trên đường đi, chúng rơi từ 12,7 đến $\qty{15.5}{cm}$, tuỳ theo tốc độ. Kết quả tốt hơn trong hai kết quả về gia tốc của chúng là $\qty{9.754(30)}{m/s^2}$. Hòn đá ở cùng nơi ấy rơi với $\qty{9.797}{m/s^2}$ [@dabbs1965]. Hai số khác nhau 1,4 độ lệch chuẩn.

## Nơi Newton không còn đúng

Bây giờ cho lực thay đổi nhiều trong phạm vi bề rộng của bó sóng. @fig:wfn-hill cho thấy một electron $\qty{1.0}{eV}$ gặp một ngọn đồi thế năng mỏng, cao $\qty{1.2}{eV}$. Một quả bóng có năng lượng này thì lần nào cũng phải quay lại. Bó sóng thì tách đôi. Một nửa đi tiếp, và một nửa quay về.

::: figure fig:wfn-hill {fig=q2-01-hill width=1}
Một bó sóng $\qty{1.0}{eV}$ gặp một ngọn đồi mỏng cao $\qty{1.2}{eV}$, tính từ phương trình Schrödinger. (a) Mật độ lúc đầu và sau $\qty{30}{fs}$, ngọn đồi vẽ màu xám. (b) Vị trí trung bình theo thời gian (nét liền), và đường đi của một quả bóng có cùng năng lượng (nét đứt).
:::

Tâm của bó sóng làm gì? Trước ngọn đồi, nó chuyển động như một quả bóng. Rồi nó chậm lại, và ở luôn gần ngọn đồi, @fig:wfn-hill (b). Định lí vẫn đúng ở mọi lúc: chính lực trung bình lên bó sóng đã làm tâm dừng lại. Nhưng không quả bóng nào chuyển động như thế. Và nếu bạn tìm electron, bạn sẽ không bao giờ thấy nó ở gần tâm. Bạn thấy nó ở xa bên trái hoặc xa bên phải.

Vậy định lí Ehrenfest luôn đúng, nhưng nó chỉ có ích khi có một điều kiện. Bó sóng phải hẹp so với quãng đường mà trên đó lực thay đổi. Khi đó trung bình của lực gần bằng lực tại vị trí trung bình, và các định luật Newton đúng cho tâm.

## Bó sóng giữ được độ hẹp bao lâu?

Trong Chương 12, Q1 đã tìm xem một bó sóng Gauss tự do loe ra thế nào. Sau thời gian $t$, bề rộng của nó là $s\sqrt{1 + (\hbar t/2ms^2)^2}$. Bề rộng tăng gấp đôi khi biểu thức dưới căn bằng 4:
$$ t_2 = \frac{2\sqrt{3}\,m s^2}{\hbar} . $$ {#eq:wfn-doubling}
Khối lượng nằm ở tử số. @tbl:wfn-doubling so sánh bốn hạt cùng xuất phát với $s = \qty{0.1}{\micro m}$.

| Hạt | Khối lượng (kg) | Thời gian để bề rộng tăng gấp đôi |
|---|---|---|
| electron | $9{,}11 \times 10^{-31}$ | $\qty{0.30}{ns}$ |
| neutron | $1{,}67 \times 10^{-27}$ | $\qty{0.55}{\micro s}$ |
| nguyên tử rubiđi | $1{,}44 \times 10^{-25}$ | $\qty{47}{\micro s}$ |
| hạt bụi, đường kính $\qty{1}{\micro m}$ | $1{,}05 \times 10^{-15}$ | 4 ngày |

: Thời gian để một bó sóng tự do có $\Delta x = \qty{0.1}{\micro m}$ rộng ra gấp đôi, theo @eq:wfn-doubling. Hạt bụi có khối lượng riêng $\qty{2000}{kg/m^3}$. {#tbl:wfn-doubling}

Một hạt bụi giữ được vị trí chính xác đến một phần mười nghìn milimét trong nhiều ngày. Mà đó là với một hạt bụi trong chân không hoàn hảo. Trong không khí, các phân tử va vào nó không ngớt, và mỗi lần va lại đo vị trí của nó thêm một lần. Với quả bóng tennis, thời gian này dài hơn tuổi của vũ trụ. Bạn cứ yên tâm dùng các định luật Newton cho nó.

Với electron thì còn tuỳ. Trong chùm của @ex:wfn-bach, lực bằng không, và các khe hẹp ngang bó sóng: ở đó bạn cần đến sóng. Trong ống hình của một chiếc tivi cũ, electron bay qua những trường thay đổi trên hàng xentimét, còn bó sóng của nó luôn nhỏ hơn một milimét. Các kĩ sư của nó đã dùng các định luật Newton, và hình vẫn nét.

::: check chk:wfn-newton
1. Với thế năng nào sau đây thì tâm của mọi bó sóng chuyển động đúng như một quả bóng: $U = 0$, $U = mgx$, $U = \frac12m\omega^2x^2$, $U = Cx^4$?
2. Một bó sóng đã tách thành hai nửa bằng nhau, một nửa gần $x = \qty{-10}{nm}$ và một nửa gần $\qty{10}{nm}$. $\langle x \rangle$ ở đâu? Bạn thấy gì khi đi tìm hạt?
3. Thời gian trong @eq:wfn-doubling thay đổi thế nào nếu hạt bụi có đường kính gấp mười lần mà $s$ vẫn như cũ?
:::
