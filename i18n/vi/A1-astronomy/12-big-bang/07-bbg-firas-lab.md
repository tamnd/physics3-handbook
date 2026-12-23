---
title: "Thực hành: nhiệt độ của vũ trụ"
source: content/A1-astronomy/12-big-bang/07-bbg-firas-lab.md
source_hash: 948c9c0f
translator: agent:m1ch08
reviewed_by: ""
---

@sec:bbg-cmb đã cho thấy phổ FIRAS và nêu nhiệt độ của nó. Một con số chép từ một bài báo có giá trị kém hơn một con số tự tìm từ dữ liệu. Vì thế bài thực hành này khớp một đường cong Planck với 43 điểm của FIRAS. Nó tìm nhiệt độ của vũ trụ cùng độ bất định, rồi hỏi đường cong khớp tốt tới mức nào.

## Bản ghi

Phổ FIRAS cuối cùng là Bảng 4 của Fixsen và các đồng nghiệp [@fixsen1996], như NASA LAMBDA công bố. Sách giữ một bản sao trong `data/A1/cobe-firas/`, ở tệp `extract/firas-monopole.csv`. Mỗi dòng ghi số sóng $1/\lambda$ theo $\mathrm{cm^{-1}}$, cường độ đo được theo megajansky trên steradian, và sai số 1 sigma của nó theo kilojansky trên steradian. Một jansky là $\qty{1e-26}{W/(m^2 Hz)}$, nên cường độ là công suất trên mỗi mét vuông, mỗi héc và mỗi steradian của bầu trời. Hai cột nữa cho phần dư so với một đường cong ở $\qty{2.725}{K}$ và mô hình bụi của thiên hà đã được trừ đi.

Sáu dòng của bảng:

| $1/\lambda$ ($\mathrm{cm^{-1}}$) | Tần số (GHz) | $I$ (MJy/sr) | $\sigma$ (kJy/sr) |
| --- | --- | --- | --- |
| 2,27 | 68,1 | 200,723 | 14 |
| 5,45 | 163,4 | 383,478 | 18 |
| 8,62 | 258,4 | 271,432 | 11 |
| 11,34 | 340,0 | 145,750 | 22 |
| 15,43 | 462,6 | 42,267 | 19 |
| 21,33 | 639,5 | 4,523 | 282 |

Các sai số rất nhỏ. Ở đỉnh, gần $\qty{5.45}{cm^{-1}}$, điểm đo chính xác tới 18 phần trong 383 000, tức một phần trong 21 000. Chỉ vài điểm cuối, nơi tín hiệu yếu và bụi của thiên hà mạnh, mới mang sai số lớn hơn.

## Đường cong và phép khớp

FIRAS đo cường độ trên mỗi đơn vị tần số, nên bài thực hành cần đường cong Planck ở dạng đó. Nhân số sóng với $c$ để được tần số, $\nu = c/\lambda$, nên $\qty{1}{cm^{-1}}$ ứng với $\qty{29.98}{GHz}$. Một vật đen ở nhiệt độ $T$ cho
$$ I_\nu = \frac{2 h \nu^3}{c^2} \, \frac{1}{e^{h\nu/k_\mathrm{B} T} - 1} , $$ {#eq:bbg-planck-nu}
theo $\mathrm{W/(m^2\,Hz)}$ cho mỗi steradian. Đây là đường cong của @eq:spc-planck, viết lại cho một dải có bề rộng cố định theo tần số.

Làm sao đánh giá một đường cong so với các điểm có độ bất định riêng? Một điểm có sai số nhỏ nên được tính nặng hơn một điểm có sai số lớn. Với mỗi điểm, lấy khoảng cách giữa dữ liệu và đường cong, đo theo đơn vị độ bất định của điểm đó, rồi cộng các bình phương:
$$ \chi^2(T) = \sum_{i=1}^{43} \left( \frac{I_i - I_\nu(\nu_i, T)}{\sigma_i} \right)^2 . $$ {#eq:bbg-chi2}
Nhiệt độ tốt nhất là nhiệt độ làm $\chi^2$ nhỏ nhất. Nếu các sai số đúng và đường cong khớp, trung bình mỗi số hạng vào khoảng 1. Khi đó $\chi^2$ ra gần số điểm trừ đi số giá trị được khớp. Gần điểm thấp nhất, $\chi^2$ là một parabol theo $T$. Những nhiệt độ ở đó nó đã tăng thêm 1 so với giá trị thấp nhất đánh dấu độ bất định 1 sigma của $T$.

## Bài thực hành

::: lab lab:bbg-cmb-temperature (Nhiệt độ của bức xạ phông vi sóng vũ trụ) {kind=data data=cobe-firas}
*Mục tiêu.* Tìm nhiệt độ của bức xạ phông vi sóng vũ trụ, cùng độ bất định, từ 43 điểm của FIRAS. Sau đó đánh giá phép khớp từ các phần dư.

*Dụng cụ.* Một máy tính có bảng tính hoặc Python.

*Dữ liệu.* 43 điểm của `data/A1/cobe-firas/extract/firas-monopole.csv` [@fixsen1996], từ $\qty{2.27}{cm^{-1}}$ tới $\qty{21.33}{cm^{-1}}$, với cường độ theo MJy/sr và sai số theo kJy/sr.

*Phân tích.*

1. Đổi mỗi số sóng thành tần số theo héc, và mỗi sai số thành MJy/sr bằng cách chia cho 1000. Vẽ cường độ theo tần số.
2. Viết @eq:bbg-planck-nu thành một công thức trong bảng tính hoặc chương trình, với kết quả theo MJy/sr. Một MJy/sr là $\qty{1e-20}{W/(m^2 Hz)}$ cho mỗi steradian.
3. Tính $\chi^2$ của @eq:bbg-chi2 cho các nhiệt độ từ $\qty{2.70}{K}$ tới $\qty{2.75}{K}$ theo bước $\qty{0.001}{K}$. Tìm bước có giá trị nhỏ nhất.
4. Lặp lại gần bước đó với bước $\qty{1e-6}{K}$. Tìm nhiệt độ tốt nhất, $\chi^2$ thấp nhất, và hai nhiệt độ ở đó $\chi^2$ lớn hơn 1.
5. Với mỗi điểm, tính phần dư $(I_i - I_\nu)/\sigma_i$ ở nhiệt độ tốt nhất, rồi vẽ nó theo tần số. Đếm các điểm vượt quá 1 và vượt quá 2.

*Kết quả.* @fig:bbg-lab-fit cho thấy các điểm và đường cong ở nhiệt độ tốt nhất, $T = \qty{2.725015}{K}$. Ở thang của hình, đường cong đi qua giữa mọi chấm. @fig:bbg-lab-chi2 cho thấy parabol của $\chi^2$, với giá trị thấp nhất 45,1. Nó tăng thêm 1 ở $\qty{2.725008}{K}$ và ở $\qty{2.725023}{K}$, nên phép khớp cho
$$ T = \qty{2.725015}{K} \pm \qty{0.000008}{K} . $$
Với 43 điểm và một giá trị được khớp, có 42 bậc tự do, và 45,1 gần với 42. Đường cong khớp tốt tới mức các sai số cho phép.

@fig:bbg-lab-residuals cho thấy các phần dư theo đơn vị sai số. Chúng phân tán quanh số không mà không có xu hướng nào. Mười hai trong 43 điểm nằm ngoài một sigma, trong khi dự kiến khoảng 14, và ba điểm nằm ngoài hai sigma, trong khi dự kiến khoảng 2. Phổ của vũ trụ là phổ vật đen trong phạm vi sai số của nó.

::: figure fig:bbg-lab-fit {fig=a1-12-lab-fit width=1 interactive=bbg-firas-fit}
43 điểm của FIRAS [@fixsen1996] và đường cong Planck khớp với chúng tốt nhất, ở $\qty{2.725015}{K}$. Các thanh sai số được vẽ dài gấp 100 lần thực tế; với độ dài thật, chúng sẽ bị các chấm che khuất. Trong bản động, bạn đặt nhiệt độ và xem đường cong trượt qua các điểm và $\chi^2$ thay đổi.
:::

::: figure fig:bbg-lab-residuals {fig=a1-12-lab-residuals width=1}
Các phần dư của phép khớp, dữ liệu trừ đường cong, theo đơn vị độ bất định của từng điểm, theo tần số. Các đường đứt nét đánh dấu một và hai sigma. Mười hai điểm nằm ngoài một sigma và ba điểm ngoài hai sigma, gần với mức ngẫu nhiên cho.
:::

::: figure fig:bbg-lab-chi2 {fig=a1-12-lab-chi2 width=0.8}
$\chi^2$ theo nhiệt độ gần giá trị thấp nhất 45,1, với 42 bậc tự do. Nơi nó đã tăng thêm 1, ở $\qty{2.725008}{K}$ và $\qty{2.725023}{K}$, đánh dấu độ bất định 1 sigma $\qty{0.000008}{K}$.
:::

*Điều phương pháp không làm được.* Độ bất định 8 micrôkelvin chỉ là độ phân tán của các điểm. FIRAS so sánh bầu trời với một vật đen bên trong thiết bị, nên mọi điểm phụ thuộc vào nhiệt kế của vật đó. Nhiệt kế được hiệu chuẩn chính xác tới khoảng 1 milikelvin, và sai số ấy dịch mọi điểm cùng nhau, nên không phép khớp nào giảm được nó. Dữ liệu cũng được công bố dưới dạng một đường cong ở $\qty{2.725}{K}$ cộng một phần dư, nên phép khớp tìm lại giá trị đó trong phạm vi độ phân tán của nó. Giá trị tốt nhất ngày nay, $\qty{2.72548}{K} \pm \qty{0.00057}{K}$, kết hợp FIRAS với các thiết bị khác [@fixsen2009].
:::

Phép khớp cũng kiểm tra quá khứ nóng. Một vũ trụ được nung nóng theo từng bước, hoặc có bụi ấm lẫn vào ánh sáng, sẽ uốn các phần dư thành một làn sóng trải qua các tần số. Fixsen và các đồng nghiệp không thấy làn sóng nào như thế. Mọi năng lượng được thêm vào sau vài tháng đầu đều nhỏ hơn khoảng một phần 10 000 năng lượng của bức xạ phông [@fixsen1996].
