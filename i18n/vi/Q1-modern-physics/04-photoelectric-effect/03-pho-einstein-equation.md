---
title: Phương trình Einstein
source: content/Q1-modern-physics/04-photoelectric-effect/03-pho-einstein-equation.md
source_hash: "666b0c13"
translator: agent
reviewed_by: ""
---

Như vậy sóng không giải thích được bốn trong năm kết quả. Tháng Ba năm 1905, Albert Einstein, khi đó là chuyên viên thẩm định ở văn phòng sáng chế tại Bern, gửi một bài báo cho tạp chí Annalen der Physik. Bài báo có tên "Về một quan điểm gợi mở liên quan đến sự tạo ra và biến đổi ánh sáng" [@einstein1905a]. Ông đề xuất rằng ánh sáng có tần số $\nu$ mang năng lượng theo từng lượng tử có độ lớn $h\nu$, và mỗi lượng tử bị hấp thụ trọn vẹn. Chỉ với ý tưởng này ông giải thích được các kết quả 2 đến 5 của @sec:pho-observations, và ông còn tiên đoán một đường thẳng mà khi đó chưa ai đo. Mục này trình bày lập luận của ông, phương trình của ông và các điều kiện để phương trình đúng.

## Các lượng tử ánh sáng

Ý tưởng này không đến từ các electron. Nó đến từ bức xạ nhiệt. Planck đã gán các bậc $h\nu$ cho các dao động tử ở thành hốc, chứ không cho ánh sáng (@sec:bbr-planck). Einstein xét chính ánh sáng. Ông tính entropy của bức xạ vật đen trong vùng mà định luật Wien đúng, $h\nu$ lớn so với $k_\mathrm{B}T$ (@eq:bbr-wien-law). Cho bức xạ có năng lượng toàn phần $E$, trong một dải tần số hẹp gần $\nu$, chiếm thể tích $\mathcal{V}_0$. Einstein tìm được rằng entropy của nó thay đổi một lượng

$$
S - S_0 = \frac{E}{h\nu}\,k_\mathrm{B}\ln\frac{\mathcal{V}}{\mathcal{V}_0}
$$ {#eq:pho-entropy}

khi cùng bức xạ đó được đặt vào thể tích nhỏ hơn $\mathcal{V}$. Ông viết thừa số $h\nu$ dưới dạng $R\beta\nu/N$, với các hằng số của định luật Planck; đó là cùng một số.

So sánh với khí lí tưởng gồm $n$ phân tử trong thể tích $\mathcal{V}_0$. Xác suất để cả $n$ phân tử cùng ở trong phần $\mathcal{V}$ tại một thời điểm là $(\mathcal{V}/\mathcal{V}_0)^n$, vì mỗi phân tử chuyển động độc lập. Theo hệ thức Boltzmann $S = k_\mathrm{B}\ln W$, entropy thay đổi một lượng $nk_\mathrm{B}\ln(\mathcal{V}/\mathcal{V}_0)$. Biểu thức này có dạng của @eq:pho-entropy với $n = E/(h\nu)$. Vì vậy Einstein kết luận rằng, về mặt entropy, bức xạ trong vùng của định luật Wien xử sự như một khí gồm các lượng tử độc lập. Có $E/(h\nu)$ lượng tử như thế, mỗi lượng tử có năng lượng $h\nu$. Ngày nay ta gọi lượng tử ánh sáng là **photon**, và Mục 5 kể lại lịch sử của cái tên này. Năng lượng của photon là

$$
E = h\nu = \frac{hc}{\lambda}.
$$ {#eq:pho-photon-energy}

Với $hc = \qty{1239.84}{eV.nm}$, photon có bước sóng $\lambda$ tính bằng nanômét có năng lượng $1239{,}84/\lambda$ tính bằng electronvôn. Ánh sáng nhìn thấy, từ $\qty{760}{nm}$ đến $\qty{380}{nm}$, mang $\qty{1.63}{eV}$ đến $\qty{3.26}{eV}$ cho mỗi photon. Lập luận chỉ đúng ở nơi định luật Wien đúng. Ở tần số thấp, nơi định luật Rayleigh-Jeans đúng, bức xạ xử sự như sóng. Năm 1909 Einstein chứng tỏ rằng định luật Planck đầy đủ cần cả hai bức tranh cùng một lúc.

## Một photon, một electron

Einstein áp dụng các lượng tử cho hiện tượng quang điện. Photon đi vào kim loại trao toàn bộ năng lượng $h\nu$ cho một electron. Electron phải dùng một phần năng lượng này để thoát ra khỏi kim loại. **Công thoát** $\phi$ là năng lượng nhỏ nhất đưa một electron từ bên trong kim loại tới chân không gần bề mặt. Nó có độ lớn vài electronvôn, @fig:pho-work-functions. Electron chỉ cần $\phi$ thì rời đi với động năng lớn nhất, nên

$$
K_\mathrm{max} = h\nu - \phi.
$$ {#eq:pho-einstein}

Đây là **phương trình Einstein về hiện tượng quang điện**. @fig:pho-one-photon cho các năng lượng.

::: figure fig:pho-one-photon {fig=q1-04-one-photon width=0.8}
Một photon, một electron: các năng lượng của phương trình Einstein. Photon trao $h\nu$ cho một electron ở đỉnh của các mức đã bị chiếm của kim loại. Electron dùng $\phi$ để tới không gian bên ngoài và giữ lại $K_\mathrm{max} = h\nu - \phi$.
:::

Vì sao phần lớn các electron rời đi với năng lượng nhỏ hơn $K_\mathrm{max}$? Trong kim loại, các electron lấp đầy các mức năng lượng từ dưới lên tới một mức trên cùng, như nước trong bình, @fig:pho-fermi-sea. Chương 13 và tập C1 giải thích vì sao lại như vậy. Công thoát là năng lượng từ mặt trên của biển này tới không gian bên ngoài. Electron nằm sâu hơn một năng lượng $\delta$ rời đi với $h\nu - \phi - \delta$. Electron mất năng lượng do va chạm trên đường tới bề mặt rời đi với năng lượng còn nhỏ hơn nữa. Chỉ các electron từ mặt trên của biển không mất năng lượng nào mới đạt tới $K_\mathrm{max}$. Hiệu điện thế hãm đo chính các electron đó.

::: figure fig:pho-fermi-sea {fig=q1-04-fermi-sea width=0.8}
Các electron của một kim loại lấp đầy các mức tới mặt trên của một biển, một hình phác không theo tỉ lệ. Công thoát $\phi$ là năng lượng từ mặt trên của biển tới không gian bên ngoài. Một photon nâng một electron từ mặt trên cho nó $K_\mathrm{max}$; một photon nâng một electron từ độ sâu $\delta$ cho nó $K_\mathrm{max} - \delta$.
:::

::: law law:pho-einstein (Phương trình Einstein về hiện tượng quang điện) {evidence=xp:pho-millikan lean="none: a law of nature tested by measurement; Section 4 tests it with the data of Millikan, and the Lean list of Q1 asks for the algebra of thm:pho-line"}
Khi ánh sáng có tần số $\nu$ chiếu vào kim loại sạch trong chân không, mỗi quang electron nhận năng lượng của một photon. Động năng lớn nhất của các quang electron là $K_\mathrm{max} = h\nu - \phi$, trong đó $\phi$ là công thoát của bề mặt. Không có electron nào rời đi khi $h\nu < \phi$. Định luật đúng khi mỗi electron nhận một photon. Điều này đúng ở cường độ của đèn và của Mặt Trời. Kim loại cũng phải đủ lạnh để $k_\mathrm{B}T$ nhỏ so với $h\nu - \phi$.
:::

Phương trình giải thích ngay các kết quả của @sec:pho-observations. Một ánh sáng mạnh hơn có nhiều photon hơn, không phải photon lớn hơn: nó giải phóng nhiều electron hơn (kết quả 1), mỗi electron có cùng năng lượng lớn nhất (kết quả 2). Năng lượng lớn nhất tăng theo một đường thẳng với $\nu$ (kết quả 3). Một photon có $h\nu < \phi$ không thể giải phóng một electron, dù có bao nhiêu photon (kết quả 4), nên tần số ngưỡng là

$$
\nu_0 = \frac{\phi}{h}, \qquad \lambda_0 = \frac{hc}{\phi}.
$$ {#eq:pho-threshold}

Và năng lượng của photon đến tại một chỗ vào một lúc. Vì vậy electron đầu tiên có thể rời đi ngay khi photon đầu tiên tới (kết quả 5). Trong ánh sáng yếu, photon ít và electron ít, nhưng chúng không phải chờ.

::: example ex:pho-sodium (Hiệu điện thế hãm của natri)
Natri có công thoát $\phi = \qty{2.75}{eV}$ [@michaelson1977]. Tìm động năng lớn nhất của các quang electron của nó trong ánh sáng tím $\qty{400}{nm}$, và hiệu điện thế hãm.

Theo @eq:pho-photon-energy photon có $h\nu = (\qty{1239.84}{eV.nm})/(\qty{400}{nm}) = \qty{3.10}{eV}$. Theo @eq:pho-einstein, $K_\mathrm{max} = \qty{3.10}{eV} - \qty{2.75}{eV} = \qty{0.35}{eV}$, và theo @eq:pho-kmax, $V_0 = \qty{0.35}{V}$. Kết quả nhỏ và nhạy với $\phi$: một số sách cho $\qty{2.36}{eV}$ với natri, và giá trị đó cho $\qty{0.74}{V}$. Một bảng công thoát chỉ đúng với các bề mặt được chuẩn bị như bảng nói.
:::

::: example ex:pho-caesium (Ngưỡng của xesi)
Xesi có công thoát nhỏ nhất trong các kim loại của @fig:pho-work-functions, $\phi = \qty{2.14}{eV}$. Tìm bước sóng ngưỡng của nó.

Theo @eq:pho-threshold, $\lambda_0 = hc/\phi = (\qty{1239.84}{eV.nm})/(\qty{2.14}{eV}) = \qty{579}{nm}$, ánh sáng vàng. Xesi phát ra electron trong ánh sáng lục, lam và tím, nhưng không trong ánh sáng da cam hoặc đỏ. Vì thế catốt của các tế bào dùng cho ánh sáng nhìn thấy chứa xesi hoặc các kim loại kiềm khác.
:::

## Công thoát

@fig:pho-work-functions cho công thoát của mười ba kim loại từ bảng của Michaelson [@michaelson1977], cùng với dải năng lượng photon của ánh sáng nhìn thấy. Các kim loại kiềm, mỗi nguyên tử có một electron liên kết lỏng, có công thoát khoảng $\qty{2}{eV}$ đến $\qty{3}{eV}$, nằm trong dải. Phần lớn các kim loại khác có $\qty{4}{eV}$ đến $\qty{6}{eV}$, nên chúng cần ánh sáng tử ngoại. Nhưng công thoát đo được còn phụ thuộc vào mặt tinh thể, vào vài lớp oxit hoặc khí trên bề mặt, và vào nhiệt độ. Các yếu tố này làm nó thay đổi tới vài phần mười electronvôn, và với kim loại kiềm trong không khí thì nhiều hơn thế. Các giá trị trong hình là cho bề mặt sạch trong chân không.

::: figure fig:pho-work-functions {fig=q1-04-work-functions width=1}
Công thoát của mười ba kim loại, các giá trị được khuyên dùng của Michaelson [@michaelson1977]. Dải tô đậm chứa năng lượng photon của ánh sáng nhìn thấy, $\qty{1.63}{eV}$ đến $\qty{3.26}{eV}$: chỉ các kim loại có thanh kết thúc bên trong dải mới phát ra electron trong ánh sáng nhìn thấy.
:::

## Đường thẳng của hiệu điện thế hãm

Với @eq:pho-kmax, phương trình Einstein trở thành một hệ thức giữa hai đại lượng đo được, hiệu điện thế hãm và tần số:

$$
eV_0 = h\nu - \phi.
$$ {#eq:pho-line}

::: theorem thm:pho-line (Hiệu điện thế hãm là một đường thẳng theo tần số) {lean="none: the algebra is a target of the Lean list of Q1 that is not written yet"}
Nếu $eV_0 = h\nu - \phi$ với mọi $\nu > \phi/h$, thì đồ thị của $V_0$ theo $\nu$ là một đường thẳng. Hệ số góc của nó là $h/e$, và tung độ gốc trên trục $V_0$ là $-\phi/e$. Nó cắt trục $\nu$ tại $\nu_0 = \phi/h$.
:::

Chứng minh chỉ là một dòng đại số: chia @eq:pho-line cho $e$ để được $V_0 = (h/e)\nu - \phi/e$. Hệ số góc không phụ thuộc vào kim loại. Vì vậy mọi kim loại cho các đường thẳng song song, dịch đi theo công thoát của chúng, @fig:pho-lines. Einstein viết tiên đoán này năm 1905, khi chưa ai đo $V_0$ tại quá vài tần số. Ông viết rằng hiệu điện thế hãm phải là một đường thẳng theo tần số, với hệ số góc không phụ thuộc vào kim loại [@einstein1905a].

::: figure fig:pho-lines {fig=q1-04-lines width=1}
Hiệu điện thế hãm theo tần số của ánh sáng với kali, natri và magie, theo phương trình Einstein với các công thoát của Michaelson. Ba đường thẳng song song, với hệ số góc $h/e$. Mỗi đường cắt trục tần số tại ngưỡng $\nu_0$ của nó.
:::

Hệ số góc là $h/e$. Đơn vị của nó là vôn trên héc, tức là vôn giây, $\unit{V.s}$. Từ năm 2019 cả $h$ và $e$ đều có giá trị chính xác trong SI, và $h/e = \qty{4.1356677e-15}{V.s}$. Năm 1905 chưa đại lượng nào được biết tốt: $h$ đến từ phép khớp của Planck năm 1901, còn $e$ từ các phép đo có sai số vài phần trăm. Vì vậy đo hệ số góc là đo $h/e$. Khi có giá trị tốt của $e$, đó cũng là phép đo $h$. Mục 4 cho thấy Millikan đã làm phép đo đó thế nào.

Công thoát là một năng lượng trên một electron, nên các bảng cho nó bằng electronvôn. Một công thoát $\qty{2.30}{eV}$ là năng lượng mà một electron nhận được khi nó đi qua một hiệu điện thế $\qty{2.30}{V}$, tức là $\qty{3.685e-19}{J}$. Trong @eq:pho-line mọi số hạng là một năng lượng; chia cho $e$, mọi số hạng là một hiệu điện thế.

## Các điều kiện

Phương trình Einstein chỉ đúng dưới bốn điều kiện, và mỗi điều kiện đều có ảnh hưởng trong phép đo.

- Bề mặt sạch và ở trong chân không. Một lớp oxit hoặc khí dày vài nguyên tử làm thay đổi $\phi$. Vì lí do này Millikan cắt một bề mặt mới của mỗi kim loại bằng một con dao bên trong chân không của ông (@fig:pho-opening).
- Mỗi electron nhận một photon. Ở cường độ của đèn, các photon đến cách xa nhau trong thời gian và không gian. Vì vậy khả năng một electron nhận hai photon quá nhỏ để thấy được. Các xung ngắn của laser đạt cường độ từ $\qty{1e14}{W/m^2}$ trở lên. Khi đó một electron có thể nhận hai photon và rời đi với năng lượng tới $2h\nu - \phi$, kể cả khi $h\nu$ nhỏ hơn $\phi$.
- Kim loại lạnh. Ở nhiệt độ $T$, mặt trên của biển trong @fig:pho-fermi-sea không sắc nét. Nó trải ra trên vài $k_\mathrm{B}T$, tức là $\qty{0.026}{eV}$ ở nhiệt độ phòng. Một vài electron nằm trên mặt trên và rời đi với năng lượng lớn hơn $h\nu - \phi$ một chút. Gần ngưỡng, sự trải ra này làm tròn góc của đường thẳng. Fowler phân tích hiện tượng này năm 1931 và dùng nó để đo $\phi$ chính xác hơn [@fowler1931].
- $V_0$ là hiệu điện thế giữa các bề mặt. Hiệu điện thế mà đồng hồ đọc được khác nó một lượng bằng hiệu điện thế tiếp xúc của hai kim loại. Lượng này dịch đường thẳng dọc theo trục $V_0$ nhưng giữ nguyên hệ số góc.

::: check chk:pho-einstein-equation
1. Tìm năng lượng, tính bằng eV, của một photon ánh sáng đỏ $\qty{650}{nm}$. Nó có giải phóng electron khỏi kali, $\phi = \qty{2.30}{eV}$, không?
2. Ánh sáng chiếu vào một kim loại đổi từ $\qty{500}{nm}$ sang $\qty{250}{nm}$. $K_\mathrm{max}$ tăng gấp đôi, hơn gấp đôi hay ít hơn gấp đôi?
3. Hai kim loại có công thoát $\qty{2.3}{eV}$ và $\qty{4.3}{eV}$. Khoảng cách theo phương thẳng đứng giữa các đường $V_0$ theo $\nu$ của chúng là bao nhiêu?
:::
