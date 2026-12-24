---
title: Trạng thái vi mô và trạng thái vĩ mô
source: content/T1-thermal-physics/14-statistics/01-stt-microstates.md
source_hash: "d98ba997"
translator: agent
reviewed_by: ""
---

Bỏ bốn đồng xu vào một chiếc cốc, lắc rồi đổ ra bàn. Hãy làm vài chục lần, mỗi lần đếm số mặt ngửa. Hai mặt ngửa sẽ xuất hiện nhiều gấp khoảng sáu lần so với bốn mặt ngửa. Vậy mà không đồng xu nào biết các đồng khác làm gì, và đồng nào cũng rơi tuỳ ý nó. Sự khác nhau ấy từ đâu ra? Chỉ cần viết ra mọi kết quả là bạn thấy ngay.

## Bốn đồng xu

Mỗi đồng xu có hai cách nằm, nên bốn đồng xu có $2 \times 2 \times 2 \times 2 = 16$ cách nằm. @fig:stt-four-coins vẽ tất cả, xếp theo số mặt ngửa. Một cách trong số đó có bốn mặt ngửa. Sáu cách có hai mặt ngửa. Không có gì thiên vị hai mặt ngửa. Chỉ là có nhiều đường dẫn tới đó hơn, thế thôi.

::: figure fig:stt-four-coins {fig=t1-14-four-coins width=0.85}
16 cách nằm của bốn đồng xu, mỗi cách là một hàng bốn hình tròn. Hình tròn đặc là mặt ngửa. Các cột được xếp theo số mặt ngửa $n$, và con số dưới mỗi cột đếm số hàng của nó.
:::

Hai từ sau đây giúp tách bạch hai cách nhìn ấy.

::: definition def:stt-microstate (Trạng thái vi mô, trạng thái vĩ mô, số trạng thái vi mô)
Một **trạng thái vi mô** của một hệ cho biết mọi điều về từng phần của hệ. Một **trạng thái vĩ mô** chỉ cho biết những gì thấy được khi không xem từng phần một. Nhiều trạng thái vi mô có thể thuộc về cùng một trạng thái vĩ mô, và số lượng của chúng gọi là **số trạng thái vi mô** $\Omega$ của trạng thái vĩ mô ấy.
:::

Với các đồng xu, trạng thái vi mô cho biết những đồng nào ngửa, còn trạng thái vĩ mô cho biết có bao nhiêu đồng ngửa. Với chất khí, trạng thái vi mô cho vị trí và vận tốc của từng phân tử. Trạng thái vĩ mô cho áp suất, thể tích và nhiệt độ. Cho tới đây, gần như mọi điều trong tập này đều nói về trạng thái vĩ mô.

Với đồng xu cân đối, cả 16 trạng thái vi mô xuất hiện thường xuyên như nhau. Vậy xác suất của một trạng thái vĩ mô là phần của nó trong toàn bộ trạng thái vi mô:
$$ P = \frac{\Omega}{\Omega_\text{all}} . $$ {#eq:stt-chance}
Hai mặt ngửa có xác suất $6/16$, còn bốn mặt ngửa có xác suất $1/16$.

Điều đó có đúng cho cả chất khí không? Vật lí coi đó là một giả thiết: *một hệ cô lập ở trạng thái cân bằng có mặt thường xuyên như nhau trong mỗi trạng thái vi mô mà nó tới được*. Chưa ai suy ra được điều này cho một chất khí thật từ các định luật chuyển động. Đó là một phỏng đoán táo bạo, và nó xứng đáng có chỗ đứng nhờ những gì rút ra được từ nó. Phần cuối của chương này đem một hệ quả của nó ra thử.

Bây giờ thì dễ phán xét hai khay ở @fig:stt-predict. Mỗi khay là một trạng thái vi mô duy nhất của 100 đồng xu, và mọi trạng thái vi mô có xác suất như nhau. Vậy cảnh lộn xộn của khay (a) hiếm đúng bằng 100 mặt ngửa của khay (b). Khay (a) trông bình thường vì có vô số khay khác trông giống nó. Ta nhìn thấy trạng thái vĩ mô, rồi tưởng đó là trạng thái vi mô.

## Đếm mà không cần danh sách

Với 100 đồng xu, không ai vẽ nổi bản danh sách. Một công thức làm việc đó.

::: derivation der:stt-binomial (Số trạng thái vi mô có $n$ mặt ngửa)
Lấy $N$ đồng xu và chọn $n$ đồng cho ngửa. Lần chọn đầu có $N$ đồng để chọn, lần thứ hai có $N - 1$, và lần cuối có $N - n + 1$. Vậy có
$$ N(N - 1)\cdots(N - n + 1) = \frac{N!}{(N - n)!} $$
cách chọn theo thứ tự. Nhưng thứ tự không quan trọng. Cùng $n$ đồng xu ấy có thể được chọn theo $n!$ thứ tự, và tất cả cho cùng một trạng thái vi mô. Vậy ta chia cho $n!$:
$$ \Omega(N, n) = \frac{N!}{n!\,(N - n)!} . $$ {#eq:stt-binomial}
Đó là *hệ số nhị thức* (math3:P1). Ở @der:mxr-chain, nó đã đếm số hình dạng của một chuỗi.
:::

::: lean der:stt-binomial
Lean kiểm tra phép suy ra này bằng cách đếm các tập hợp. Một trạng thái vi mô là tập hợp gồm $n$ đồng xu ngửa. Lean chỉ ra rằng số tập hợp này nhân với $n!$ bằng $N(N - 1)\cdots(N - n + 1)$. Vậy số tập hợp là @eq:stt-binomial, với mọi $n \le N$.
:::

Với bốn đồng xu và hai mặt ngửa, nó cho $24/(2 \times 2) = 6$, đúng như trong hình.

::: example ex:stt-hundred (Một trăm đồng xu)
Tìm xác suất để 100 đồng xu cho đúng 50 mặt ngửa, và xác suất để chúng cho 100 mặt ngửa.

*Giải.* Có $2^{100} = 1{,}268 \times 10^{30}$ trạng thái vi mô. Theo @eq:stt-binomial, 50 mặt ngửa có
$$ \Omega(100, 50) = \frac{100!}{50!\,50!} = 1.009 \times 10^{29} , $$
nên $P = 1{,}009 \times 10^{29}/(1{,}268 \times 10^{30}) = 0{,}0796$. Cứ khoảng 13 lần tung thì một lần có đúng 50 mặt ngửa. Một trăm mặt ngửa là một trạng thái vi mô duy nhất, và $P = 1/2^{100} = 7{,}9 \times 10^{-31}$.

*Kiểm tra.* Vũ trụ có tuổi khoảng $4{,}4 \times 10^{17}$ giây. Cứ mỗi giây ấy tung cả 100 đồng xu một lần, thì xác suất thấy 100 mặt ngửa ít nhất một lần là $3{,}5 \times 10^{-13}$. Không định luật nào cấm điều đó. Chỉ là nó không xảy ra.
:::

## Vì sao số lớn trông như chắc chắn

@fig:stt-macrostates cho xác suất của từng trạng thái vĩ mô với 4, 20 và 100 đồng xu. Trong mỗi phần, trục đi từ không có mặt ngửa nào tới toàn mặt ngửa. Với bốn đồng xu, gần như chuyện gì cũng có thể xảy ra. Với 100 đồng xu, cứ 100 lần tung thì 96 lần có từ 40 tới 60 mặt ngửa. Với 1000 đồng xu, một tỉ lệ nằm ngoài khoảng ấy xuất hiện chừng hai lần trong mười tỉ lần tung.

::: figure fig:stt-macrostates {fig=t1-14-macrostates width=1 interactive=stt-coins}
Xác suất của mỗi tỉ lệ mặt ngửa với (a) 4, (b) 20 và (c) 100 đồng xu. Mỗi đồ thị có thang đo theo cột cao nhất của chính nó. Càng nhiều đồng xu, các tỉ lệ dễ gặp càng dồn lại quanh một nửa.
:::

Đỉnh ấy hẹp lại nhanh tới đâu? @der:mxr-chain đã làm sẵn việc này. Các mắt xích ở đó chỉ sang phải hoặc sang trái, như các đồng xu ngửa hoặc sấp. Viết $n = N/2 + s$, để $s$ là phần mặt ngửa dư ra so với một nửa. Khi đó, với $N$ lớn,
$$ \Omega \approx \Omega_\mathrm{max}\, e^{-2s^2/N} . $$ {#eq:stt-bell}
Đó là một đường cong hình chuông, *phân bố chuẩn* của thống kê. Độ lệch chuẩn của nó là
$$ \sigma = \tfrac12\sqrt{N} , \qquad \frac{\sigma}{N} = \frac{1}{2\sqrt{N}} . $$ {#eq:stt-width}
Bề rộng tăng theo $N$, nhưng chỉ tăng như căn bậc hai của nó. Vậy nếu so với tổng số đồng xu thì nó co lại. Với 100 đồng xu nó là 5 %, với mười nghìn đồng xu nó là 0,5 %, và với một triệu đồng xu là 0,05 %.

Một chất khí có nhiều phần hơn thế rất nhiều. Lấy không khí của một hơi thở, khoảng $10^{22}$ phân tử. Ở mỗi thời điểm, mỗi phân tử nằm ở nửa trái hoặc nửa phải của bình chứa, giống như một đồng xu. Số phân tử ở bên trái lệch khỏi một nửa chừng năm phần trong $10^{12}$. Không đồng hồ đo nào thấy được điều đó.

::: example ex:stt-one-percent (Dư ra một phần trăm)
Một chai có $N = 10^{22}$ phân tử. Khả năng để nửa bên trái chứa nhiều hơn mức phải có 1 % là bao nhiêu?

*Giải.* Nửa trái phải có $N/2$, nên phần dư là $s = 0{,}01 \times N/2 = 0{,}005N$. Theo @eq:stt-bell, xác suất ấy nhỏ hơn xác suất chia đều theo thừa số
$$ e^{-2s^2/N} = e^{-5 \times 10^{-5} N} = e^{-5 \times 10^{17}} = 10^{-2.2 \times 10^{17}} . $$
*Kiểm tra.* So sánh với 100 đồng xu và cũng 1 % ấy. Khi đó $s = 0{,}5$, chưa tới một đồng xu, và thừa số là $e^{-0{,}005}$. Một nhúm phân tử thì dồn lại một chỗ suốt ngày. Một số lớn phân tử thì không bao giờ. Vật lí của từng phân tử là như nhau trong cả hai trường hợp.
:::

## Chiều đi tới

Bây giờ hãy nhìn lại chất khí ùa vào bình rỗng ở Chương 7. Lúc đầu, mọi phân tử của nó ở nửa bên trái. Đó là một trạng thái vĩ mô, và nó có một số trạng thái vi mô nhất định. Các phân tử bay và va vào nhau, nên chất khí lang thang từ trạng thái vi mô này sang trạng thái vi mô khác. Nó không có đích và không có kế hoạch. Nhưng trong hầu hết các trạng thái vi mô mà nó tới được, các phân tử tản ra khắp cả hai nửa. Vậy đó là nơi bạn gặp nó.

Có bao giờ nó quay về không? Chuyển động của các phân tử cho phép điều đó. Với bốn phân tử, cứ 16 lần nhìn thì gặp một lần, như Chương 7 đã nói. Với $N$ phân tử thì cứ $2^N$ lần nhìn mới gặp một lần. Với một chất khí thật, thời gian bạn phải chờ dài tới mức tuổi của Vũ trụ chẳng thấm vào đâu. Nguyên lí thứ hai là một phát biểu về những số lớn. Nó cho mọi việc một chiều đi, vì số cách để tản ra nhiều hơn hẳn số cách để tụ lại.

::: check chk:stt-microstates
1. Tung ba đồng xu. Liệt kê các trạng thái vi mô của trạng thái vĩ mô có một mặt ngửa.
2. Tìm số trạng thái vi mô có 3 mặt ngửa trong 10 đồng xu, và xác suất của nó.
3. Một lần tung 100 đồng xu cho 60 mặt ngửa. Theo @eq:stt-bell, điều này hiếm hơn 50 mặt ngửa bao nhiêu lần?
4. Bề rộng tương đối của đỉnh thay đổi theo thừa số nào khi số đồng xu tăng từ 100 lên 10 000?
5. Một trò xổ số rút 6 số trong 49 số. Có người nói bộ 1, 2, 3, 4, 5, 6 không bao giờ trúng được. Bộ ấy có khó trúng hơn những vé khác không?
:::
