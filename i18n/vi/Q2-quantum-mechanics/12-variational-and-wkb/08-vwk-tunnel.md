---
title: Trở lại với tốc độ xuyên hầm
source: content/Q2-quantum-mechanics/12-variational-and-wkb/08-vwk-tunnel.md
source_hash: "219e8dea"
translator: agent
reviewed_by: ""
---

Ở Chương 3, bạn cắt một quả đồi thành những lát mỏng và tìm ra $T \approx e^{-G}$ (@eq:tnl-gamow). Với một rào vuông, có một thừa số đứng trước, lớn tới 4. Với một quả đồi trơn tru, ta đã hứa rằng 1 là một giá trị tốt, mà không đưa ra lí do. Bây giờ bạn thấy được một thừa số như thế đến từ đâu. Nó không liên quan gì đến phần bên trong quả đồi. Nó sinh ra ở hai mép.

## Hai loại mép

Hãy lấy một hạt có năng lượng $E$ đến từ bên trái. Gần mép thứ nhất có một sóng đi vào, một sóng đi trở ra, và một cái đuôi. Cái đuôi lớn đến đâu? Điều đó tuỳ vào hình dạng của mép.

::: derivation der:vwk-edges (Một mép cho lọt vào bao nhiêu)
*Mép sắc.* Thế năng nhảy từ dưới $E$ lên trên $E$. Ở bên trái, số sóng là $k$, còn ở bên phải, cái đuôi có hằng số $\kappa$. Giá trị và độ dốc phải khớp nhau ở mép, như ở Chương 3. Với một sóng tới có độ cao 1, cái đuôi bắt đầu ở độ cao
$$ t = \frac{2k}{k + i\kappa} , \qquad |t|^2 = \frac{4k^2}{k^2 + \kappa^2} . $$

*Lấy phần chung ra.* Theo @eq:vwk-wkb, độ cao của sóng là $C/\sqrt{k}$, với $k = p/\hbar$. Theo @eq:vwk-tail, độ cao của đuôi là $D/\sqrt{\kappa}$. Con số đáng kể là $s = |D|^2/|C|^2$. Nó bằng $|t|^2\kappa/k$, nên
$$ s = \frac{4k\kappa}{k^2 + \kappa^2} . $$ {#eq:vwk-sharp}

*Mép mềm.* Gần một điểm quay lui mềm, sóng là đường cong của @fig:vwk-turning. Nó như nhau với mọi độ dốc, nên $s$ là một con số cố định. Ở xa bên trái, đường cong là $2 \times \frac{1}{\sqrt{k}}\sin(\dots)$, nếu cái đuôi ở xa bên phải là $\frac{1}{\sqrt{\kappa}}\,e^{-\int\kappa\,\mathrm{d}x}$ (math3:N4). Một hàm sin có độ cao 2 gồm hai sóng có độ cao 1, một sóng đi sang phải và một sóng đi sang trái. Vậy sóng tới và cái đuôi có cùng con số đứng trước:
$$ s = 1 . $$

*Đường ra.* Ở mép thứ hai, cái đuôi biến thành một sóng đi ra. Cũng phép tính ấy cho cùng $s$, với $k$ và $\kappa$ của mép đó.
:::

Hai mép và quãng đường ở giữa nhân với nhau. Đây là tốc độ xuyên hầm với thừa số đứng trước đúng:
$$ T \approx s_1\,s_2\,e^{-G} , \qquad s = \begin{cases} 1 & \text{mép mềm} \\ 4k\kappa/(k^2 + \kappa^2) & \text{mép sắc} \end{cases} $$ {#eq:vwk-tunnel}

Với một mép sắc cao $U$, tính từ mặt sàn phía trước nó, $k^2$ đi theo $E$ và $\kappa^2$ đi theo $U - E$. Khi đó $s = 4\sqrt{\varepsilon(1 - \varepsilon)}$ với $\varepsilon = E/U$. Hai mép giống nhau cho $16\,\varepsilon(1 - \varepsilon)$, và đó là thừa số của @eq:tnl-thick.

::: figure fig:vwk-edges {fig=q2-12-edges width=1}
Thừa số $s$ của một mép. (a) Hai loại mép. (b) Với một mép sắc, $s$ phụ thuộc vào việc năng lượng nằm cao đến đâu trên mép. Nó không bao giờ vượt quá 2. Với một mép mềm, $s = 1$.
:::

@fig:vwk-edges cho thấy một mép không bao giờ làm được nhiều. Nếu năng lượng nằm giữa 7 và 93 phần trăm của độ cao, $s$ nằm giữa 1 và 2. Vì thế ở Chương 3, chỉ số mũ thôi đã đủ.

::: example ex:vwk-triangle (Một rào thế có một mép sắc)
Các electron có $\qty{1.0}{eV}$ gặp một rào thế nhảy lên $\qty{2.0}{eV}$ rồi hạ xuống, mỗi nanômét hạ $\qty{2.0}{eV}$. Một kim loại trong điện trường mạnh trông như thế. Phần nào lọt qua được?

*Số mũ.* Rào kết thúc ở nơi $U = E$, sau $\qty{0.5}{nm}$. Diện tích dưới $\kappa$ bằng $\frac23$ độ rộng nhân với giá trị lớn nhất:
$$ G = 2 \times \tfrac23 \times \qty{0.5}{nm} \times \qty{5.123}{nm^{-1}} = 3.42 , \qquad e^{-G} = 0.033 . $$

*Hai mép.* Mép thứ nhất sắc với $\varepsilon = \frac12$, nên $s_1 = 2$. Mép thứ hai là một sườn dốc, nên $s_2 = 1$.

*Kết quả.* $T \approx 2 \times 1 \times 0{,}033 = 0{,}066$. Máy tính tìm được 0,064.

*Đọc kết quả.* Nếu bỏ qua hai mép, kết quả chỉ bằng một nửa giá trị đúng. Nếu tính cả hai mép, sai số là 2 phần trăm.
:::

## Sắc hay mềm?

Trong phần dự đoán, bạn đã so hai rào thế có cùng độ cao và độ rộng. Rào sắc có hai mép tốt hơn. Nhưng rào mềm thì ít cản trở hơn ở bên trong. Hãy lấy hai rào của @ex:tnl-round. Quả đồi tròn có $G = 11{,}4$ và thừa số đứng trước bằng 1. Cái hộp có $G = 14{,}5$ và thừa số đứng trước bằng 4. Khi đó
$$ \frac{T_\mathrm{round}}{T_\mathrm{box}} = \frac{1}{4}\,e^{14.5 - 11.4} \approx 5.5 . $$
Nếu chỉ nhìn các số mũ, bạn sẽ chờ đợi 22. Vậy rào mềm cho lọt qua nhiều hơn, nhưng không nhiều như ta tưởng ở Chương 3. Với một rào dày hơn, lợi thế của nó tăng không giới hạn, vì số mũ tăng còn hai mép thì vẫn như cũ.

## Gần đỉnh

Còn một nơi nữa mà @eq:vwk-tunnel không dùng được. Nếu năng lượng đến gần đỉnh của một quả đồi trơn tru, hai điểm quay lui tiến lại sát nhau. Giữa chúng không còn chỗ cho một cái đuôi, và $e^{-G}$ tiến tới 1. Nhưng ở đỉnh, khoảng một nửa số hạt bị phản xạ. Một công thức tốt hơn cho một đỉnh tròn là
$$ T \approx \frac{1}{1 + e^{G}} . $$ {#eq:vwk-top}
Khi $G$ lớn, nó giống như $e^{-G}$. Ở đỉnh, $G = 0$, và $T = \frac12$. Trên đỉnh, $G$ âm, và $T$ tiến tới 1. Với một quả đồi có dạng parabol, công thức này chính xác.

::: figure fig:vwk-hill-rates {fig=q2-12-hill-rates width=1}
Các electron ở một quả đồi trơn tru cao $\qty{2.0}{eV}$. (a) Quả đồi. (b) Phần truyền qua của nó theo năng lượng. Đen: máy tính. Đỏ: @eq:vwk-top. Nét đứt: $e^{-G}$, quá cao ở gần đỉnh.
:::

@fig:vwk-hill-rates cho thấy cả hai quy tắc với một quả đồi trơn tru. Dưới đỉnh, chúng khác nhau ít. Gần đỉnh, chỉ quy tắc thứ hai là có nghĩa.

## Thêm một lần với thori

Một hạt nhân có một mép sắc ở phía trong, và con dốc dài của lực đẩy điện ở phía ngoài. Vậy @eq:tnl-alpha-life còn thiếu một thừa số $s$. Với thori, quả đồi cao $\qty{28.4}{MeV}$ ở mép, và $Q$ là $\qty{4.08}{MeV}$. Như thế $\varepsilon = 0{,}144$ và
$$ s = 4\sqrt{0.144 \times 0.856} = 1.40 . $$
Hạt alpha thoát ra thường xuyên gấp 1,4 lần, và chu kì bán rã giảm từ 55 xuống 39 tỉ năm. Giá trị đo được là 14 tỉ năm.

Vậy công thức tốt hơn đi đúng hướng, nhưng vẫn chưa đúng. Nó không thể đúng được. Ta chưa biết rõ mép của hạt nhân. Nếu bán kính $r_1$ chỉ lớn thêm $\qty{0.25}{fm}$, chu kì bán rã giảm xuống còn khoảng một phần ba, và khoảng chênh lệch biến mất. Ta cũng không biết bốn nucleon ghép thành một hạt alpha ở mép thường xuyên đến đâu. Với poloni 210, quy tắc của @tbl:tnl-alpha cho sự phân rã nhanh gấp 9 lần thực tế. Khi có thêm $s$, thừa số này là 15. Thừa số đứng trước của một quy tắc chỉ đáng để ý khi đã biết số mũ. Ở đây ta biết số mũ chưa đủ chính xác. $G$ vào khoảng 90, và chỉ cần $G$ sai đi 1 là tốc độ phải nhân hoặc chia cho $e = 2{,}7$. Như thế đã nhiều hơn tác dụng của $s$.

::: check chk:vwk-tunnel
1. Một rào vuông có độ cao $U_0$. Hãy so các thừa số đứng trước khi $E = \frac12U_0$ và khi $E = \frac{1}{10}U_0$.
2. Vì sao một sườn dốc mềm có thể cho nhiều hạt lọt qua hơn một bức tường sắc, dù thừa số $s$ của một mép sắc có thể lớn hơn?
3. Một hạt có năng lượng đúng bằng đỉnh của một quả đồi trơn tru. Một viên bi sẽ làm gì, và @eq:vwk-top nói gì?
:::
