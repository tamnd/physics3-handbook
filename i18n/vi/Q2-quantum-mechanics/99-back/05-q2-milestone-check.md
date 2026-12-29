---
title: Bài kiểm tra cột mốc
source: content/Q2-quantum-mechanics/99-back/05-q2-milestone-check.md
source_hash: "e8a3f3aa"
translator: agent
reviewed_by: ""
---

Cột mốc của cuốn sách này có hai nửa. Ở nửa thứ nhất, bạn giải bài toán nguyên tử hiđrô, từ một tờ giấy trắng đến $n^2$ trạng thái của nó. Ở nửa thứ hai, bạn hiệu chỉnh vạch đỏ của hiđrô cho đến khi nó khớp với phép đo. Trang này giúp bạn kiểm tra cả hai. Sau đó là bốn bài toán nối các chương với nhau.

## Hiđrô từ một tờ giấy trắng

Lấy một tờ giấy và gấp sách lại. Viết ra năng lượng của một proton và một electron, rồi đi tiếp cho đến khi có các mức và số trạng thái. Bảng dưới đây ghi các trạm trên đường đi. Chỉ nhìn vào một dòng khi bạn bị mắc, rồi lại đi tiếp mà không mở sách.

| Trạm | Điều phải có trên giấy của bạn | Xem |
| --- | --- | --- |
| 1 | Hai hạt trở thành một, với khối lượng rút gọn $\mu$ | @eq:hyd-split |
| 2 | Phần góc đã xong: $\psi = (u/r)\,Y_l^{m_l}$, và một phương trình cho $u(r)$ | @eq:agm-u, @eq:agm-radial |
| 3 | Độ dài và năng lượng theo đơn vị của nguyên tử, $a$ và $E_\mathrm{R}$ | @eq:hyd-units, @eq:hyd-unitless |
| 4 | Hai đầu: $u$ khởi đầu như $\rho^{l+1}$ và tắt như $e^{-\kappa\rho}$ | @eq:hyd-series |
| 5 | Quy tắc đi từ một hệ số đến hệ số tiếp theo | @eq:hyd-recursion |
| 6 | Chuỗi phải dừng lại, nên $\kappa = 1/n$ với $n = k + l + 1$ | @eq:hyd-n |
| 7 | $E_n = -E_\mathrm{R}/n^2$ | @eq:hyd-levels |
| 8 | $n$ giá trị của $l$, mỗi giá trị có $2l + 1$ trạng thái: $n^2$, và $2n^2$ khi kể cả spin | @eq:hyd-squares |

: Con đường từ hai hạt đến các trạng thái của hiđrô. {#tbl:q2-stations}

Hãy nói thành lời vì sao chuỗi phải dừng lại. Các mức sinh ra ở đúng chỗ này, và cũng chính chỗ này hay bị người đọc lướt qua nhất. Nếu chuỗi không bao giờ dừng, $u$ lớn lên như $e^{+\kappa\rho}$ ở xa, và không nguyên tử nào trông như thế.

## Vạch đỏ

Giờ đến các con số. Hãy tính bước sóng của ánh sáng phát ra khi đi từ $n = 3$ xuống $n = 2$. Giá trị của NIST là $\qty{656.279}{nm}$ trong không khí, với độ bất định chuẩn $\qty{0.003}{nm}$ [@kramida2026].

| Bước | H-alpha trong không khí (nm) | Tính được trừ đo được (nm) |
| --- | --- | --- |
| hạt nhân đứng yên | 655.9311 | $-0.348$ |
| hạt nhân cũng chuyển động: khối lượng rút gọn | 656.2883 | $+0.009$ |
| tốc độ và spin của electron: tâm của cấu trúc tinh tế | 656.2793 | $+0.0003$ |

: Vạch đỏ của hiđrô qua ba bước. {#tbl:q2-red-line}

Dòng thứ hai là kết quả của mẫu nguyên tử Bohr trong Q1. Nó dài quá ba lần độ bất định chuẩn, và Q1 đành phải dừng ở đó. Dòng thứ ba lấp khoảng hở ấy. Vạch đỏ có bảy thành phần nằm sát nhau (@fig:ptb-red-line), và nếu không có dụng cụ tinh thì ánh sáng của đèn chỉ cho thấy tâm của chúng. Trong tâm ấy, mỗi thành phần được tính theo độ sáng của nó.

Con số cuối cùng nói gì? Khoảng hở còn lại bằng một phần mười độ bất định của phép đo. Vậy phép đo này không thấy khác biệt nào giữa tính toán và tự nhiên. Nó không chứng minh rằng tính toán đúng đến $\qty{0.0003}{nm}$. Muốn có phép thử chặt hơn, bạn phải tách các thành phần của vạch ra. Bài thực hành của Chương 11 làm việc đó. Ở đấy, bốn trong sáu vạch khớp đến ba phần trong một trăm triệu (@tbl:ptb-rests). Hai vạch kia còn một phần dư cỡ một gigahéc, chính là độ dịch mà Lamb đã tìm ra.

## Một lối rẽ sai

Giả sử bước cuối của bạn cho $\qty{656.461}{nm}$ chứ không phải $\qty{656.279}{nm}$. Khoảng hở là $\qty{0.18}{nm}$. Làm gì bây giờ?

*Nhìn độ lớn.* Khoảng hở là 280 phần triệu của bước sóng. Các hiệu chỉnh do tốc độ và spin cỡ $\alpha^2$, tức là 53 phần triệu, nhân với một số nhỏ hơn một. Không chỗ sai nào trong chúng tạo ra được một khoảng hở lớn gấp năm lần $\alpha^2$.

*Nhìn các vạch khác.* Hãy tính vạch lam lục, vạch lam và vạch tím theo cùng cách. Vạch nào cũng quá dài, và gần như cùng một phần: 280 phần triệu. Nếu sai ở một mức thì một vạch đã đổi nhiều hơn các vạch khác. Vậy có một thứ nhân tất cả các bước sóng với cùng một thừa số.

*Tìm thừa số.* Nó là 1,00028, chiết suất của không khí. Công thức cho bước sóng trong chân không, còn bảng của NIST ghi các vạch nhìn thấy theo bước sóng trong không khí. Chia cho chiết suất, và khoảng hở biến mất.

Hai thói quen đã tìm ra chỗ sai: hỏi xem mỗi hiệu chỉnh có thể lớn đến đâu, và thử một ý trên nhiều vạch chứ không chỉ một. Con số 656,461 không sai. Nó trả lời một câu hỏi khác.

## Hai nửa có gì chung

Nửa thứ nhất không cần phổ nào đo được. Nó bắt đầu từ một phương trình và đòi hỏi rằng hàm sóng phải tắt dần ở xa. Nửa thứ hai không cần phương trình nào mới. Nó hỏi nửa thứ nhất đã bỏ qua những gì, những thứ ấy lớn bao nhiêu, và phải đưa chúng vào theo thứ tự nào. Phần lớn vật lí được làm theo cách này: lời giải chính xác của một bài toán đơn giản, rồi các hiệu chỉnh, lớn nhất trước, và sau mỗi hiệu chỉnh lại nhìn vào dữ liệu.

## Những bài toán nối các chương

Hãy giải mỗi bài trên giấy trước khi đọc đáp án của nó.

1. *Một vạch bên cạnh vạch đỏ.* Ion $\mathrm{He^+}$ là một hạt nhân điện tích $2e$ với một electron. (a) Chứng tỏ rằng ánh sáng của nó từ $n = 6$ xuống $n = 4$ sẽ có đúng bước sóng của H-alpha, nếu cả hai hạt nhân đứng yên. (b) Hạt nhân heli có $m_\mathrm{e}/m_\alpha = 1{,}371 \times 10^{-4}$, proton có $m_\mathrm{e}/m_\mathrm{p} = 5{,}446 \times 10^{-4}$. Vạch nào ngắn hơn, và ngắn hơn bao nhiêu? (Chương 8)
2. *Đèn có cho thấy được không?* Các nguyên tử hiđrô ở $\qty{300}{K}$ bay về phía bạn và bay ra xa bạn. Hiệu ứng Doppler làm vạch đỏ rộng $\Delta f = f\sqrt{8\ln 2\;k_\mathrm{B}T/(Mc^2)}$ ở nửa chiều cao của nó, với $f = \qty{4.567e14}{Hz}$ và $Mc^2 = \qty{938.8}{MeV}$. (a) Tính độ rộng ấy. (b) So sánh nó với độ tách tinh tế của mức $n = 2$, $\qty{10.95}{GHz}$, với độ dịch Lamb $\qty{1.06}{GHz}$ và với độ rộng tự nhiên $\qty{0.1}{GHz}$. Bạn thấy được thứ nào trong ánh sáng của một cái đèn? (c) Làm lạnh đèn bằng nitơ lỏng, ở $\qty{77}{K}$, có giúp được gì không? (Chương 11 và Chương 13)
3. *Nhìn vào giữa chừng.* Một nguyên tử ở trạng thái 1. Một xung đúng cộng hưởng quay nó đi 180°. (a) Lúc cuối, xác suất của trạng thái 2 là bao nhiêu? (b) Bây giờ hãy cắt xung thành hai nửa, và đo xem nguyên tử ở trạng thái nào giữa hai nửa ấy. Lúc cuối, xác suất của trạng thái 2 là bao nhiêu? (c) Cắt xung thành ba phần bằng nhau và đo sau mỗi phần. (Các Chương 5, 9 và 13)
4. *Một cái giếng rò.* Một electron ở trong một cái giếng rộng $\qty{1.00}{nm}$. Bên trái là tường cứng. Bên phải là một cái rào cao $\qty{1.00}{eV}$ và dày $\qty{1.00}{nm}$, và phía sau rào thì electron tự do. (a) Tìm mức thấp nhất, coi như cái rào kéo dài mãi. (b) Tìm xác suất $T$ để xuyên qua rào trong một lần va. (c) Mỗi giây có bao nhiêu lần va, và electron ở lại trung bình bao lâu? (d) Mức ấy rộng bao nhiêu? (Các Chương 2, 3 và 6)

### Đáp án

1. (a) Các mức của $\mathrm{He^+}$ là $-4E_\mathrm{R}/n^2 = -E_\mathrm{R}/(n/2)^2$ (@sec:hyd-relatives). Vậy $n = 6$ và $n = 4$ nằm đúng chỗ hiđrô có $n = 3$ và $n = 2$. (b) Bước sóng tỉ lệ với $1/\mu$, tức là với $1 + m_\mathrm{e}/M$. Hạt nhân nặng hơn chuyển động ít hơn, và vạch của nó ngắn hơn, ngắn hơn một phần $5{,}446 \times 10^{-4} - 1{,}371 \times 10^{-4} = 4{,}075 \times 10^{-4}$. Với $\qty{656.5}{nm}$, đó là $\qty{0.267}{nm}$. Một cái đèn chứa cả hai khí cho thấy hai vạch đỏ cạnh nhau, và khoảng cách giữa chúng cân được các hạt nhân.
2. (a) Với $k_\mathrm{B}T = \qty{0.02585}{eV}$, căn bậc hai bằng $1{,}236 \times 10^{-5}$, nên $\Delta f = \qty{5.6}{GHz}$. (b) Độ tách của mức $n = 2$ lớn gấp khoảng hai lần độ rộng, nên vạch hiện ra hai nửa. Độ dịch Lamb và độ rộng tự nhiên thì bị che khuất. (c) Độ rộng tỉ lệ với $\sqrt T$, và giảm còn $\qty{2.9}{GHz}$. Cấu trúc tinh tế hiện rõ hơn, nhưng độ dịch Lamb vẫn bị che khuất. Vì thế Lamb và Retherford không dùng ánh sáng. Họ dùng vi sóng, có tần số thấp đến mức hiệu ứng Doppler hầu như không ảnh hưởng gì (@sec:ptb-fine).
3. (a) $P_2 = \sin^2 90° = 1$ (@eq:tdp-rabi). (b) Sau nửa xung, cả hai trạng thái có xác suất $\frac12$. Phép đo đưa nguyên tử vào một trong hai (@sec:brk-measurement). Từ trạng thái nào thì nửa xung thứ hai cũng dẫn đến trạng thái 2 với xác suất $\frac12$. Vậy $P_2 = \frac12$. (c) Mỗi phần quay đi 60° và đổi trạng thái với xác suất $\sin^2 30° = \frac14$. Từ $P$ trước một phần, bạn có $\frac34P + \frac14(1 - P) = \frac14 + \frac12P$ sau phần ấy. Kết quả lần lượt là $\frac14$, $\frac38$ và $\frac7{16}$. Khi không nhìn, các biên độ cộng lại thành 1. Khi có nhìn, bạn cộng các xác suất, và không bao giờ vượt quá một nửa.
4. (a) Ở trong giếng $u = \sin kx$, ở ngoài là một sóng tắt như $e^{-\kappa x}$. Điều kiện ở mép là $k\cot ka = -\kappa$, trường hợp lẻ của @eq:sst-branches. Với $k^2 = E/0{,}0381$ và $\kappa^2 = (1 - E)/0{,}0381$, tính bằng nanômét và electronvôn, cách thử dần cho $E = \qty{0.259}{eV}$, $k = \qty{2.61}{nm^{-1}}$ và $\kappa = \qty{4.41}{nm^{-1}}$. (b) @eq:tnl-barrier cho $T = 4{,}5 \times 10^{-4}$. (c) Tốc độ là $v = \sqrt{2E/m_\mathrm{e}} = \qty{3.0e5}{m/s}$. Quãng đường đi và về là $\qty{2.00}{nm}$, nên mỗi giây electron va vào rào $1{,}5 \times 10^{14}$ lần. Tốc độ thoát là $1{,}5 \times 10^{14} \times 4{,}5 \times 10^{-4} = \qty{6.8e10}{s^{-1}}$, và thời gian ở lại trung bình là $\qty{15}{ps}$. (d) $\Gamma = \hbar/\tau = \qty{45}{\micro eV}$ (@eq:cmt-line). Hình ảnh các lần va chỉ cho đúng cỡ độ lớn. Tính toán đầy đủ cho $\qty{18}{ps}$, vì sóng ăn sâu $1/\kappa = \qty{0.23}{nm}$ vào trong rào, và đường đi của nó dài hơn cái giếng.
