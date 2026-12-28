---
title: Đáp số được chứng nhận
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/05-nlf-nist.md
source_hash: "513bb54f"
translator: agent:m1ch08
reviewed_by: ""
---

Một chương trình khớp có thể sai theo những cách không đồ thị nào cho thấy. Nó có thể mang một dấu sai trong ma trận Jacobi, dừng quá sớm, hoặc mất chữ số. Cách để biết là khớp những bài toán đã biết đáp số. NIST lưu giữ những bài toán như vậy, và mục này chạy chương trình của chương trên ba bài trong số đó.

## Các bài toán của NIST

Bộ dữ liệu tham chiếu thống kê (StRD) của NIST có 27 bài toán phi tuyến [@nist-strd-nonlinear]. NIST xếp 8 bài vào mức khó thấp, 11 bài vào mức trung bình và 8 bài vào mức cao. Với mỗi bài, NIST cho các số đọc, mô hình, hai điểm xuất phát và đáp số được chứng nhận. Điểm xuất phát thứ nhất nằm xa đáp số, điểm thứ hai nằm gần. Các giá trị được chứng nhận được tính bằng số học 128 bit và được xác nhận bởi ít nhất hai chương trình dùng đạo hàm chính xác. Chúng được in tới 11 chữ số. Eckerle4, bài toán mở đầu chương, là một trong 27 bài đó.

Ba bài nữa dùng để thử chương trình ở đây:

| Bài toán | Mô hình | Số tham số | Số số đọc | Mức khó |
| --- | --- | --- | --- | --- |
| Misra1a | $b_1 (1 - e^{-b_2 x})$ | 2 | 14 | thấp |
| Thurber | tỉ số của hai đa thức bậc ba theo $x$ | 7 | 37 | cao |
| MGH09 | @eq:nlf-mgh09 | 4 | 11 | cao |

Misra1a lấy từ một nghiên cứu về vật liệu nha khoa: lượng chất bị hấp phụ $y$ tăng dần tới mức $b_1$ khi áp suất $x$ tăng. Thurber mô tả độ linh động của electron trong một chất bán dẫn theo logarit của mật độ. MGH09 là bài toán của @sec:nlf-traps. Không số đọc nào mang độ bất định, nên chương trình khớp với $u = 1$, và $\chi^2$ là tổng bình phương phần dư.

## Đếm chữ số

NIST đo mức độ khớp bằng sai số tương đối logarit. Một giá trị $v$ lẽ ra phải bằng $c$ có
$$ \text{digits} = -\log_{10} \frac{|v - c|}{|c|} , $$ {#eq:nlf-lre}
giới hạn trong khoảng từ 0 đến 11. Sai số tương đối $10^{-4}$ cho 4 chữ số, còn một giá trị lớn gấp đôi cho 0. Gói mã viết nó trong vài dòng:

```go file=examples/F6/nlfit/nlfit.go region=digits
// Digits returns the number of significant digits that v shares with the
// certified value c: the log relative error -log10(|v - c| / |c|) that
// NIST uses, between 0 and 11, the digits that NIST prints.
func Digits(v, c float64) float64 {
    if v == c {
        return 11
    }
    return math.Max(0, math.Min(11, -math.Log10(math.Abs(v-c)/math.Abs(c))))
}
```

Với mỗi phép khớp, phép kiểm đếm chữ số của từng tham số và giữ lại số nhỏ nhất. Nó cũng so tổng bình phương phần dư và các độ lệch chuẩn đã nhân hệ số của @sec:nlf-covariance với giá trị được chứng nhận của chúng.

## Sáu phép khớp bằng hai phương pháp

`TestNIST` và `TestNISTRuns` khớp mỗi bài toán từ cả hai điểm xuất phát, bằng LM và bằng Gauss-Newton:

| Bài toán | Xuất phát | Số bước LM (bị từ chối) | Chữ số của LM | Gauss-Newton |
| --- | --- | --- | --- | --- |
| Misra1a | 1 | 37 (32) | 9,6 | 10,5 chữ số sau 8 bước |
| Misra1a | 2 | 5 (0) | 9,6 | 11 chữ số sau 5 bước |
| Thurber | 1 | 40 (42) | 7,4 | không hội tụ sau 1000 bước |
| Thurber | 2 | 30 (31) | 7,6 | 8,5 chữ số sau 40 bước |
| MGH09 | 1 | 192 (193) | 8,1 | chạy mất; dừng sau 50 bước |
| MGH09 | 2 | 33 (35) | 7,3 | cực tiểu giả sau 97 bước, 0 chữ số |

LM tới đáp số được chứng nhận từ cả sáu điểm xuất phát, với 7,3 đến 9,6 chữ số cho mọi tham số (@fig:nlf-nist-digits). Tổng bình phương phần dư trùng tới ít nhất 10,4 chữ số, và các độ lệch chuẩn đã nhân hệ số tới ít nhất 6,7. `TestNIST` kiểm từng độ lệch chuẩn tới $10^{-6}$ giá trị được chứng nhận của nó.

::: figure fig:nlf-nist-digits {fig=f6-03-nist-digits width=1}
Số chữ số mà các tham số đã khớp trùng với giá trị được chứng nhận của NIST, lấy số nhỏ nhất trên các tham số của mỗi phép khớp, cho sáu lần chạy của bảng. Chấm đặc: LM. Chấm rỗng: Gauss-Newton. Dấu chéo ở 0 đánh dấu một lần chạy Gauss-Newton không hội tụ. Từ điểm xuất phát thứ hai của MGH09, Gauss-Newton hội tụ về cực tiểu giả của @fig:nlf-mgh09.
:::

Gauss-Newton thất bại ba lần trong sáu. Từ điểm xuất phát thứ nhất của Thurber, nó không bao giờ ổn định. Từ điểm xuất phát thứ nhất của MGH09, nó chạy mất, và sau 50 bước tổng bình phương đã vượt một triệu. Từ điểm xuất phát thứ hai của MGH09, nó hội tụ về cực tiểu giả của @sec:nlf-traps mà không báo lỗi nào.

Khi Gauss-Newton hội tụ, nó cho nhiều chữ số hơn LM, có khi đủ cả 11. Lí do nằm ở điểm dừng. LM dừng khi bước kế tiếp không dời tham số nào quá $10^{-8}$ lần độ lớn của nó, và nó không đi bước đó. Gauss-Newton đi bước nhỏ đó trước rồi mới dừng. Bước cuối của LM bị bỏ đi, kéo theo một hai chữ số.

## Vì sao không được 11 chữ số

Tổng bình phương có nhiều chữ số đúng hơn các tham số, và đó không phải tình cờ. Ở đáy thung lũng, $\chi^2$ thay đổi theo bình phương của độ thay đổi tham số. Sai số $10^{-9}$ ở một tham số chỉ dời tổng đi cỡ $10^{-18}$ lần chính nó, nhỏ hơn sai số làm tròn của máy tính. Vậy mọi phương pháp so sánh các tổng bình phương đều không định vị được cực tiểu tới hơn khoảng một nửa số chữ số của phép tính, tức gần 8 (@sec:rts-minima). LM so sánh các tổng bình phương khi quyết định nhận hay từ chối một bước.

Bảy chữ số vẫn nhiều hơn hẳn mức mà bất kì phép đo nào cần. Giá trị được chứng nhận của $b_1$ trong Misra1a là 238,94212918, với độ lệch chuẩn 2,7. Chỉ ba chữ số đầu nói lên điều gì đó về vật liệu nha khoa; các chữ số còn lại chỉ thử phép tính. Một chương trình đạt 4 hay 5 chữ số trên các bài toán này là đủ tốt cho dữ liệu, miễn là nó tới đó từ cả hai điểm xuất phát.

::: example ex:nlf-misra (Misra1a từ điểm xuất phát thứ nhất của NIST)
Mười bốn số đọc của Misra1a chạy từ $x = 77.6$ đến 760 và từ $y = 10.07$ đến 81,78. Điểm xuất phát thứ nhất của NIST là $b_1 = 500$, $b_2 = 10^{-4}$. Hãy khớp mô hình $b_1(1 - e^{-b_2 x})$ bằng LM.

*Ước lượng.* Các số đọc vẫn còn tăng ở $x = 760$, nên mức $b_1$ nằm trên 82. Gần đầu đường cong, $1 - e^{-b_2 x} \approx b_2 x$, nên độ dốc ban đầu của các số đọc là $b_1 b_2$. Hai số đọc đầu cho $(14.73 - 10.07)/(114.9 - 77.6) = 0.125$. Phép khớp nên giữ $b_1 b_2$ gần 0,12 hay 0,13 và tìm cách chia tích đó ra.

*Giải.* Tại điểm xuất phát, tổng bình phương là 10 780, vì $b_1 b_2 = 0.05$ quá nhỏ. Bước đầu vọt quá tới $b_1 = 674.17$ và $b_2 = 2.01 \times 10^{-4}$, và tổng giảm xuống 586. Sau ba bước, nó còn 19,86, với $b_1 = 504.86$. Lúc này đường đi đã tới một thung lũng dài và cong, dọc theo đó $b_1 b_2$ nằm trong khoảng 0,122 đến 0,132 (@fig:nlf-misra). Các bước từ 3 đến 32 đều theo cùng một kiểu. Bước ở $\lambda = 10^{-3}$ được thử và bị từ chối, bước ở $10^{-2}$ được nhận, rồi $\lambda$ lùi về $10^{-3}$. Phương pháp bò dọc thung lũng qua 30 bước ngắn. Sau bước 30, $b_1 = 280.09$ và tổng là 1,808. Hai bước sau, bước ở $10^{-3}$ không còn bị từ chối nữa. Năm bước với $\lambda$ giảm từ $10^{-3}$ xuống $10^{-7}$ rồi tới
$$ b_1 = 238.94212918 , \qquad b_2 = 5.5015643 \times 10^{-4} , $$
với tổng bình phương 0,12455138894. Tổng cộng có 37 bước được nhận và 32 bước bị từ chối, và mỗi tham số có 9,6 chữ số.

*Kiểm tra.* Tích $b_1 b_2 = 0.1315$ gần với độ dốc ban đầu trong phần ước lượng. Mức $b_1 = 239$ nằm cao hơn hẳn số đọc cuối, đúng như phần ước lượng đòi hỏi.
:::

::: figure fig:nlf-misra {fig=f6-03-misra width=1}
Misra1a bằng LM từ điểm xuất phát thứ nhất của NIST. (a) Mười bốn số đọc, đường cong tại điểm xuất phát (chấm chấm), sau 3 bước (nét đứt) và ở cuối (màu nhấn). (b) Đường đi của LM trên bản đồ tổng bình phương, vẽ bằng các đường mức ở 0,3, 1, 3, 10, 30, 100 và 1000, với $b_2$ tính theo đơn vị $10^{-4}$. Đường đi vọt quá ở bước đầu, rồi đi theo thung lũng cong mà dọc theo đó $b_1 b_2$ hầu như không đổi, xuống tới các giá trị được chứng nhận (chấm).
:::

Gauss-Newton từ cùng điểm xuất phát làm một việc bất ngờ. Bước đầu của nó ném $b_1$ tới $-3767$. Thế mà nó vẫn hội tụ sau 8 bước, với 10,5 chữ số. Một bước đầu quá đà không phải lúc nào cũng làm hỏng phép khớp, nhưng không có gì hứa rằng nó sẽ quay về.

::: simulation sim:nlf-mlfit (Các phép khớp được thử với NIST và với thí nghiệm mô phỏng) {sim=mlfit}
Chương trình `sims/F6/mlfit` chứa LM và Gauss-Newton như trong chương này, và một phép khớp hợp lí cực đại bằng phương pháp Newton trên $-\ln L$ như ở Chương 2. Nó chạy sáu phép khớp của bảng, từ cả hai điểm xuất phát của NIST, và ghi lại số bước và số chữ số của từng phép. Sau đó nó thử các độ bất định bằng thí nghiệm mô phỏng, như ở @sec:lik-toys. Một thí nghiệm mô phỏng cho phép khớp bình phương tối thiểu là đường cộng hưởng mô phỏng của @fig:nlf-lorentz, với $H = 1$, $f_0 = 880$ Hz, $\Gamma = 4$ Hz và $u = 0.02$, mỗi 1 Hz từ 860 đến 900 Hz. Một thí nghiệm mô phỏng cho phép khớp hợp lí là 100 sự kiện rút từ một mật độ Lorentz có tâm 880 Hz và nửa độ rộng 2 Hz. Độ lệch chuẩn hoá là tâm đã khớp trừ 880 Hz, chia cho độ bất định của nó. Qua 10 000 thí nghiệm mô phỏng mỗi loại, độ lệch chuẩn hoá của LM có trung bình $-0.004$ và độ rộng 1,004, còn của phép khớp hợp lí là 0,024 và 1,010. Trung bình của 10 000 độ lệch chuẩn hoá dao động cỡ 0,01, và với một hạt giống khác, phép khớp hợp lí cho 0,009 và 1,000.
:::

## Khi nào nó thất bại

Một chương trình qua được các phép thử này vẫn có thể thất bại với bài toán của bạn. Các đáp số được chứng nhận thử phép tính và phương pháp trên những điểm xuất phát mà NIST chọn. Chúng không thử mô hình, điểm xuất phát hay độ bất định của bạn. Qua được Misra1a không nói gì về một đỉnh có hai cực tiểu trong dữ liệu của bạn.

Các chữ số đo mức trùng với giá trị được chứng nhận, chứ không phải với tự nhiên. Với Eckerle4, phần dư cho thấy chính mô hình sai (@sec:nlf-covariance). Đáp số được chứng nhận của nó vẫn đúng tới 11 chữ số, như một câu trả lời cho một câu hỏi sai.

::: check chk:nlf-nist
1. Một chương trình trả về 238,9421 cho giá trị được chứng nhận 238,94212918. Nó trùng bao nhiêu chữ số?
2. LM trùng với tổng bình phương được chứng nhận tới 10,4 chữ số, nhưng với các tham số chỉ tới 7,3. Vì sao hai con số này khác nhau?
3. Gauss-Newton được 11 chữ số trên Misra1a từ điểm xuất phát thứ hai, LM chỉ được 9,6. Gauss-Newton có phải là phương pháp tốt hơn không?
:::
