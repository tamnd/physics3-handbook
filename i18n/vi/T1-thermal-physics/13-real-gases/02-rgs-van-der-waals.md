---
title: Phương trình van der Waals
source: content/T1-thermal-physics/13-real-gases/02-rgs-van-der-waals.md
source_hash: "b1a33190"
translator: agent
reviewed_by: ""
---

Năm 1873, Johannes Diderik van der Waals, một thầy giáo ở Den Haag, nộp luận án của mình ở Leiden. Luận án có tên *Về sự liên tục của trạng thái khí và trạng thái lỏng*. Ông đã đọc về chiếc ống của Andrews, và ông muốn có một phương trình cho tất cả những gì chiếc ống cho thấy. Phương trình mà ông tìm ra có hai phần hiệu chỉnh so với khí lí tưởng, và mỗi phần chỉ là một con số.

## Hai phần hiệu chỉnh

*Kích thước.* Tâm của các phân tử không thể chuyển động trong toàn bộ $V_\mathrm{m}$. Như trong @der:rgs-pair, chúng bị cấm vào một thể tích $b$ cho mỗi mol. Nếu không có lực hút, áp suất là $RT/(V_\mathrm{m} - b)$, lớn hơn trong khí lí tưởng.

*Lực hút.* Một phân tử ở sâu trong lòng khí bị hút đều từ mọi phía. Một phân tử sắp đập vào thành chỉ có láng giềng ở phía sau. Chúng kéo nó lại, và nó đập vào thành nhẹ hơn. Lực kéo lên một phân tử tăng theo mật độ của các láng giềng. Số phân tử đập vào thành cũng tăng theo mật độ. Vì thế áp suất giảm đi một lượng tỉ lệ với bình phương mật độ, $a/V_\mathrm{m}^2$.

::: definition def:rgs-vdw (Phương trình van der Waals)
**Phương trình van der Waals** cho một mol khí là
$$ p = \frac{RT}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2} . $$ {#eq:rgs-vdw}
Hằng số $a$ đo lực hút giữa các phân tử, còn $b$ đo kích thước của chúng. Cả hai là của riêng chất khí và không phụ thuộc vào nhiệt độ.
:::

| Chất khí | $a$ (\unit{Pa.m^6/mol^2}) | $b$ (\unit{cm^3/mol}) |
| --- | --- | --- |
| Heli | 0,00345 | 23,6 |
| Hiđrô | 0,0247 | 26,6 |
| Nitơ | 0,137 | 38,6 |
| Argon | 0,136 | 32,2 |
| Metan | 0,230 | 43,1 |
| Cacbon điôxit | 0,366 | 42,8 |
| Nước | 0,553 | 30,5 |

: Hằng số van der Waals của một số chất khí, tính từ điểm tới hạn đo được [@lemmon2026] theo @eq:rgs-ab-critical của mục sau. Bảng số trong các sách khác hơi khác, vì chúng xuất phát từ những phép đo khác. Giá trị 0,364 của cacbon điôxit trong @exr:mxr-vdw-energy là một giá trị như thế. {#tbl:rgs-ab}

Hãy nhìn dọc hai cột số. Các kích thước đều xấp xỉ nhau, chênh không quá hai lần. Còn lực hút chênh nhau tới 160 lần, từ heli, chất khí cuối cùng mà con người hoá lỏng được, tới nước. Chỉ với hai cột, bảng cho biết vì sao heli gần như ở đâu cũng là chất khí, còn nước thì không.

Khi khí loãng, cả hai phần hiệu chỉnh đều gộp vào hệ số virial thứ hai. Với $V_\mathrm{m}$ lớn hơn $b$ nhiều, số hạng đầu là $RT/V_\mathrm{m} \cdot (1 + b/V_\mathrm{m})$, nên
$$ B = b - \frac{a}{RT} . $$ {#eq:rgs-b-vdw}
Công thức này có dạng của các đường trong @fig:rgs-virial. Nó âm khi lạnh và tăng dần tới $b$ khi nóng. Nó không chính xác. Với nitơ, nó đặt nhiệt độ Boyle $a/(Rb)$ ở \qty{426}{K}, còn giá trị đo là \qty{326}{K}.

::: example ex:rgs-bottle (Bình cacbon điôxit)
Một bình thép \qty{10}{L} chứa \qty{4.4}{kg} cacbon điôxit ở \qty{300}{K}. Áp kế chỉ bao nhiêu?

*Hình dung.* Đây là bình thứ ba của @fig:rgs-predict. Có \qty{100}{mol} trong \qty{10}{L}, nên $V_\mathrm{m} = \qty{0.10}{L/mol} = \qty{1.00e-4}{m^3/mol}$. Nó chỉ bằng 2,3 lần $b$, nên phải chờ đợi những hiệu chỉnh lớn.

*Giải.* Phương trình khí lí tưởng cho $8{,}314 \times 300/10^{-4} = \qty{2.49e7}{Pa}$, tức \qty{249}{bar}. Kích thước làm nó lớn lên:
$$ \frac{RT}{V_\mathrm{m} - b} = \frac{8.314 \times 300}{(1.000 - 0.428) \times 10^{-4}} = \qty{4.36e7}{Pa} . $$
Lực hút lấy đi $a/V_\mathrm{m}^2 = 0{,}366/10^{-8} = \qty{3.66e7}{Pa}$. Hiệu còn lại là \qty{0.70e7}{Pa}, tức khoảng \qty{70}{bar}.

*Kiểm tra.* Áp suất đo được là \qty{67}{bar}. Hai số hạng, số hạng nào cũng lớn hơn áp suất lí tưởng, gần như triệt tiêu nhau, và phần còn lại chỉ lệch vài phần trăm.
:::

Đó là lời đáp cho bình cacbon điôxit trong câu hỏi về ba cái bình. Áp kế chỉ \qty{282}{bar} với heli, \qty{280}{bar} với nitơ và \qty{67}{bar} với cacbon điôxit. Heli hầu như không hút, nên chỉ có kích thước là đáng kể. Ở nitơ, lực hút mạnh hơn, nhưng ở mật độ này kích thước đã thắng. Phương trình cho 323 và \qty{270}{bar} với hai chất đầu. Nó cho ước lượng tốt, nhưng không thay được bảng số.

## Năng lượng

Khí lí tưởng có cùng một năng lượng ở mọi thể tích. Khí thực thì không, vì kéo các phân tử ra xa nhau phải tốn năng lượng. Phương trình năng lượng @eq:mxr-energy cho biết tốn bao nhiêu. Độ dốc của áp suất là $(\partial p/\partial T)_V = R/(V_\mathrm{m} - b)$, nên
$$ \left(\frac{\partial U}{\partial V}\right)_T = \frac{RT}{V_\mathrm{m} - b} - p = \frac{a}{V_\mathrm{m}^2} . $$ {#eq:rgs-internal}
Chỉ có lực hút xuất hiện. Với một mol, năng lượng là $U = C_VT - a/V_\mathrm{m}$ cộng một hằng số, đúng như @exr:mxr-vdw-energy đã yêu cầu bạn chứng minh. Một chất khí giãn ra mà không trao đổi nhiệt và công thì phải lạnh đi, vì các phân tử của nó phải trèo ra khỏi lực hút của nhau. Mức lạnh đi này nhỏ khi khí loãng và lớn khi khí đặc. Cũng chính lực hút ấy làm lạnh không khí trong các máy sản xuất nitơ lỏng, khi nó chảy qua van tiết lưu ở áp suất cao.

## Chỗ uốn

Giờ hãy vẽ các đường đẳng nhiệt theo @eq:rgs-vdw (@fig:rgs-isotherms). Ở nhiệt độ cao, chúng giống như của khí lí tưởng. Dưới \qty{304}{K}, đường của cacbon điôxit có một chỗ uốn. Hãy đi từ bên phải, bắt đầu với khí loãng, và làm cho nó đặc dần. Áp suất tăng tới một cực đại, giảm xuống một cực tiểu, rồi tăng dốc đứng. Phần dốc đứng ở bên trái gần như không nhượng bộ khi bị ép. Chất lỏng xử sự đúng như vậy. Một phương trình mô tả cả chất khí lẫn chất lỏng.

::: figure fig:rgs-isotherms {fig=t1-13-isotherms width=1 interactive=rgs-vdw}
Các đường đẳng nhiệt của cacbon điôxit. (a) Đo được [@lemmon2026]. Dưới đường nét đứt, chất khí và chất lỏng nằm cùng nhau, và áp suất giữ nguyên. (b) Theo phương trình van der Waals ở cùng các nhiệt độ. Dưới nhiệt độ tới hạn, đường đẳng nhiệt có một chỗ uốn. Trong hình động, bạn chọn $a$, $b$ và nhiệt độ.
:::

Nhưng phần nằm giữa cực đại và cực tiểu không thể có thật. Ở đó áp suất tăng khi thể tích tăng. Giả sử một nửa lượng chất tình cờ co lại một chút, còn nửa kia phình ra. Áp suất giảm trong nửa bị co và tăng trong nửa phình ra. Thế là nửa phình ra ép nửa kia mạnh thêm, và sự chênh lệch lớn dần. Một trạng thái như thế tan rã ngay lập tức. Trong ống của Andrews, nó tách thành chất lỏng và chất khí.

Chuyện đó xảy ra ở áp suất nào? Năng lượng Helmholtz quyết định. Lượng chất ở nhiệt độ không đổi, và theo @eq:fre-f-falls, nó dừng lại ở nơi $F$ thấp nhất. Với một mol, độ dốc của $F$ theo $V_\mathrm{m}$ là $-p$. Khí van der Waals cho
$$ F = -RT\ln(V_\mathrm{m} - b) - \frac{a}{V_\mathrm{m}} + f(T) , $$ {#eq:rgs-f}
trong đó $f(T)$ chỉ phụ thuộc vào nhiệt độ. Bạn có thể kiểm tra bằng một phép lấy đạo hàm. Ở nơi đường đẳng nhiệt có chỗ uốn, đường cong này có một chỗ gồ (@fig:rgs-maxwell).

::: derivation der:rgs-maxwell (Hai pha dưới một tiếp tuyến)
Giả sử một phần $x$ của mol là khí, có thể tích mol $V_\mathrm{g}$, và phần còn lại là chất lỏng, có $V_\mathrm{l}$. Thể tích cộng lại, và năng lượng Helmholtz cũng vậy:
$$ V_\mathrm{m} = (1-x)V_\mathrm{l} + xV_\mathrm{g} , \qquad F = (1-x)F_\mathrm{l} + xF_\mathrm{g} . $$ {#eq:rgs-lever}
Khi $x$ đi từ 0 tới 1, điểm này chạy dọc đoạn thẳng nối hai điểm của đường cong. Vậy lượng chất có thể chọn bất kì đoạn thẳng nào nối hai điểm trên đường cong của nó, nếu đoạn ấy có $F$ thấp hơn.

Đoạn thấp nhất là đoạn tiếp xúc với đường cong từ phía dưới ở cả hai đầu. Không phần nào của đường cong nằm dưới nó. Giờ hãy đọc xem tiếp tuyến chung này nói gì. Độ dốc của nó là $-p$ ở cả hai đầu, nên chất lỏng và chất khí có cùng áp suất $p_\mathrm{s}$. Độ dốc của đoạn thẳng cũng bằng độ hạ chia cho khoảng cách:
$$ F_\mathrm{l} - F_\mathrm{g} = p_\mathrm{s}\,(V_\mathrm{g} - V_\mathrm{l}) . $$ {#eq:rgs-tangent}
Mặt khác, dọc theo đường cong, $F$ hạ một lượng bằng diện tích dưới đường đẳng nhiệt:
$$ F_\mathrm{l} - F_\mathrm{g} = \int_{V_\mathrm{l}}^{V_\mathrm{g}} p\,\mathrm{d}V_\mathrm{m} . $$
Hình chữ nhật dưới đoạn nằm ngang và diện tích dưới chỗ uốn bằng nhau. Vậy đoạn thẳng ở $p_\mathrm{s}$ cắt chỗ uốn thành hai mảnh có cùng diện tích, một mảnh ở dưới và một mảnh ở trên nó.
:::

::: lean der:rgs-maxwell
Lean kiểm tra phép suy ra này cho một đường cong $F$ bất kì có độ dốc $-p$. Theo giả thiết, đường thẳng có độ dốc $-p_\mathrm{s}$ tiếp xúc với đường cong tại $V_\mathrm{l}$ và $V_\mathrm{g}$. Lean chỉ ra @eq:rgs-tangent và tích phân của $p - p_\mathrm{s}$ giữa hai thể tích bằng không. Vậy hai diện tích bằng nhau.
:::

::: definition def:rgs-maxwell (Phép dựng Maxwell)
**Phép dựng Maxwell** thay chỗ uốn của một đường đẳng nhiệt bằng một đoạn nằm ngang cắt ra hai diện tích bằng nhau ở phía dưới và phía trên. Đoạn này nằm ở áp suất $p_\mathrm{s}$ mà ở đó chất khí và chất lỏng cân bằng với nhau, và nó kết thúc ở các thể tích mol $V_\mathrm{l}$ và $V_\mathrm{g}$ của chúng.
:::

::: figure fig:rgs-maxwell {fig=t1-13-maxwell width=1}
Cacbon điôxit ở \qty{280}{K} theo phương trình van der Waals. (a) Đường đẳng nhiệt. Đoạn nằm ngang ở \qty{52.6}{bar} cắt ra hai diện tích bằng nhau. (b) Năng lượng Helmholtz của một mol. Một số hạng bậc nhất, không làm đổi kết luận nào, đã được trừ đi để nhìn rõ chỗ gồ. Đường nét đứt tiếp xúc với đường cong ở hai điểm. Trên đường ấy, một phần của mol là chất lỏng và một phần là chất khí.
:::

@eq:rgs-tangent còn có thể đọc là $F_\mathrm{l} + p_\mathrm{s}V_\mathrm{l} = F_\mathrm{g} + p_\mathrm{s}V_\mathrm{g}$. Hai pha có cùng năng lượng Gibbs. Đó chính là quy tắc cho hai pha nằm cạnh nhau, @eq:phs-equal-g của Chương 12, nên mọi thứ khớp với nhau.

Maxwell đưa ra quy tắc hai diện tích bằng nhau trong một bài giảng năm 1875 [@maxwell1875]. Ông hình dung lượng chất đi ra dọc theo chỗ uốn rồi trở về dọc theo đoạn thẳng. Đó là một chu trình ở một nhiệt độ duy nhất, nên theo nguyên lí thứ hai nó không thể sinh công, và hai diện tích phải triệt tiêu nhau.

::: simulation sim:rgs-vdw (Đoạn nằm ngang cho một chất khí bất kì) {sim=vdw}
Chương trình `sims/T1/vdw` tìm đoạn nằm ngang bằng cách thử dần. Nó lấy $a$ và $b$ từ điểm tới hạn đo được của chất khí. Sau đó nó thử một áp suất nằm giữa cực tiểu và cực đại của chỗ uốn, rồi so hai diện tích. Nó cứ chia đôi khoảng áp suất như thế cho tới khi hai diện tích bằng nhau. Với cacbon điôxit ở \qty{13.1}{°C}, đường đẳng nhiệt lạnh nhất của @fig:rgs-isotherms, đoạn này nằm ở \qty{57.6}{bar}. Nó chạy từ 85,6 tới \qty{235.2}{cm^3/mol}, và mỗi mảnh của chỗ uốn có diện tích \qty{20.0}{J/mol}. Đoạn đo được nằm ở \qty{48.6}{bar} và chạy từ 52,6 tới \qty{292.8}{cm^3/mol} [@lemmon2026]. Vậy phương trình cho một bức tranh đúng, nhưng chất lỏng của nó chiếm quá nhiều chỗ. Gần điểm tới hạn, hai mảnh co lại: ở \qty{21.5}{°C}, mỗi mảnh chỉ còn \qty{5.6}{J/mol}. Bạn chọn chất khí khác trong @tbl:rgs-ab bằng cờ `-gas`, ví dụ `-gas N2`, và các nhiệt độ bằng `-t`.
:::

::: example ex:rgs-lever (Bao nhiêu phần là chất lỏng?)
Trong một bình ở \qty{23.4}{°C} (\qty{296.5}{K}), cacbon điôxit có $V_\mathrm{m} = \qty{100}{cm^3/mol}$. Theo phép đo, chất lỏng và chất khí cân bằng ở nhiệt độ này có thể tích mol lần lượt là \qty{60.0}{cm^3/mol} và \qty{196.1}{cm^3/mol}. Bao nhiêu phần số mol là chất lỏng, và chất lỏng chiếm bao nhiêu phần của bình?

*Giải.* Theo @eq:rgs-lever, phần khí là
$$ x = \frac{V_\mathrm{m} - V_\mathrm{l}}{V_\mathrm{g} - V_\mathrm{l}} = \frac{100 - 60.0}{196.1 - 60.0} = 0.294 , $$
nên 0,706 số mol là chất lỏng. Chất lỏng của một mol chiếm $0{,}706 \times 60{,}0 = \qty{42.4}{cm^3}$ trong 100. Trong bình dựng đứng, nó dâng lên gần nửa bình.

*Kiểm tra.* Khí chiếm hơn nửa bình mà chỉ giữ chưa tới một phần ba số mol. Đúng như phải thế, vì nó loãng hơn.
:::

## Ở lại trên chỗ uốn một lúc

Những phần của chỗ uốn nằm giữa đoạn nằm ngang và cực đại, hoặc cực tiểu, không phải là vô nghĩa. Ở đó áp suất giảm khi thể tích tăng, nên những xáo trộn nhỏ tự tắt đi. Chỉ có việc tách thành hai pha mới hạ thấp được $F$ thêm nữa, và việc ấy cần một khởi đầu: giọt đầu tiên, hoặc bọt đầu tiên. Nếu lượng chất sạch và yên tĩnh, nó có thể chờ ở đó rất lâu. Một trạng thái như thế gọi là *giả bền*.

Bạn đã thấy cả hai loại. Nước sạch trong một chiếc cốc nhẵn đặt trong lò vi sóng có thể vượt quá \qty{100}{°C} mà không sôi, rồi sôi trào lên khi chiếc thìa chạm vào. Không khí ẩm rất sạch có thể bị làm lạnh xuống thấp hơn nhiều so với điểm mà đáng lẽ sương phải đọng lại. Đường đi của một hạt chuyển động nhanh hiện ra trong đó thành một vệt giọt nước. Cực tiểu của chỗ uốn thậm chí có thể nằm dưới số không. Một chất lỏng có thể bị kéo căng như sợi dây, và cây cối làm điều đó với nước trong thân của chúng mỗi ngày nắng.

::: check chk:rgs-van-der-waals
1. Bạn sẽ thay đổi hằng số nào để mô tả các phân tử hút nhau mạnh hơn? Khi đó áp suất tăng hay giảm?
2. Không khí ở \qty{1}{bar} và \qty{300}{K} có $V_\mathrm{m} = \qty{24.9}{L/mol}$. Dùng hằng số của nitơ để cho biết hai phần hiệu chỉnh lớn bao nhiêu phần trăm.
3. Vì sao $b$ không có mặt trong $(\partial U/\partial V)_T$?
4. Trên đoạn nằm ngang trong @fig:rgs-maxwell, thể tích tăng gấp đôi còn áp suất giữ nguyên. Cái gì thay đổi trong bình?
5. Nếu hai diện tích không bằng nhau thì điều gì sẽ xảy ra với một chu trình ở một nhiệt độ?
:::
