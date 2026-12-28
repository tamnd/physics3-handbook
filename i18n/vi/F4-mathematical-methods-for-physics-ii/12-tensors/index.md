---
title: Tenxơ Descartes
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/index.md
source_hash: "366f674f"
translator: agent
reviewed_by: ""
---

Dán hai sợi chỉ vào một chiếc điện thoại, cách nhau \qty{6.0}{cm}, treo nó lên một cái giá bằng hai sợi chỉ dài \qty{50}{cm}, rồi vặn nhẹ cho nó xoay. Điện thoại quay qua quay lại quanh đường thẳng đứng nằm giữa hai sợi chỉ. Treo nó với cạnh dài thẳng đứng thì mỗi lần dao động đi và về mất \qty{0.98}{s}. Với cạnh ngắn thẳng đứng thì mất \qty{2.02}{s}, còn khi nằm ngang thì \qty{2.24}{s}. Bây giờ treo nó theo một góc, sao cho đường chéo của mặt máy thẳng đứng (@fig:tns-opening). Đường chéo nằm giữa cạnh dài và cạnh ngắn, lệch $26^\circ$ so với cạnh dài, nên bạn có thể đoán chu kì nằm giữa hai chu kì đầu, có lẽ gần trung bình của chúng là \qty{1.50}{s}. Thực ra nó bằng \qty{1.25}{s}. Vì sao lại là con số ấy, và làm sao bạn có thể tìm ra nó mà không cần treo điện thoại lên?

::: figure fig:tns-opening {fig=f4-12-opening width=1}
Một chiếc điện thoại \qty{171}{g}, kích thước \qty{147.6}{mm} nhân \qty{71.6}{mm} nhân \qty{7.8}{mm}, treo trên hai sợi chỉ cách nhau \qty{6.0}{cm} và dài \qty{50}{cm} (vẽ ngắn hơn), xoay quanh đường nét đứt thẳng đứng. (a) Cạnh dài thẳng đứng: mỗi dao động mất \qty{0.98}{s}. (b) Cạnh ngắn thẳng đứng: \qty{2.02}{s}. (c) Nằm ngang, bề dày thẳng đứng: \qty{2.24}{s}. (d) Treo theo một góc, đường chéo của mặt máy thẳng đứng, hai sợi chỉ buộc vào một ống hút nhẹ: \qty{1.25}{s}. Các chu kì này là của một hộp đồng chất có cùng kích thước và khối lượng.
:::

Trên hai sợi chỉ, chu kì tỉ lệ với căn bậc hai của mômen quán tính $I$ quanh đường thẳng đứng. Với hai sợi chỉ dài $\ell$ cách nhau $d$, chu kì là $T = (4\pi/d)\sqrt{I\ell/(mg)}$, và bài thực hành của chương sẽ cho thấy vì sao. Như vậy bốn chu kì là bốn mômen quán tính. Coi điện thoại là một hộp đồng chất. Quanh cạnh dài, cạnh ngắn và bề dày của nó, các mômen quán tính là \qty{7.39e-5}{kg m^2}, \qty{3.11e-4}{kg m^2} và \qty{3.84e-4}{kg m^2}. Quanh đường chéo, mômen quán tính không phải trung bình của hai giá trị đầu, \qty{1.93e-4}{kg m^2}, mà là \qty{1.19e-4}{kg m^2}. Nó được tính từ một bảng chín số, tenxơ quán tính, theo một quy tắc dùng được cho mọi trục. Trong hệ trục dọc theo các cạnh của điện thoại, sáu trong chín số bằng không. Trong hệ trục đi theo đường chéo thì không như vậy, và chương này nói về việc một bảng như thế thay đổi ra sao khi các trục quay.

Trước hết chương viết các vectơ và các tích của chúng bằng chỉ số, nhờ đó những đồng nhất thức dài trở nên ngắn gọn (@sec:tns-index). Sau đó chương quay các trục, tìm xem các thành phần của một vectơ và của một bảng thay đổi thế nào, và lấy quy tắc của bảng làm phép thử để nhận ra một tenxơ (@sec:tns-rotations). Tenxơ quán tính nối mômen động lượng với chuyển động quay, và cho thấy vì sao hai vectơ này không nhất thiết cùng hướng (@sec:tns-inertia). Tenxơ ứng suất cho lực trên một mặt cắt bất kì qua một vật chịu tải, từ vỏ lon nước ngọt đến con bu lông (@sec:tns-stress). Trong một tinh thể, dòng nhiệt và điện trường không nhất thiết đi theo tác nhân đẩy chúng, và các bảng nối chúng cũng là tenxơ (@sec:tns-media). Ba con số dựng từ một tenxơ giữ nguyên trong mọi hệ trục, và chúng cho các giá trị chính mà không cần tìm góc trước (@sec:tns-invariants). Bài thực hành treo một chiếc điện thoại trên hai sợi chỉ và kiểm tra quy tắc biến đổi khi quay trục bằng bốn chu kì (@sec:tns-phone-lab). Chương kết thúc bằng những nhầm lẫn thường gặp khi làm việc với tenxơ.

Math 3.0 cho các chứng minh. Tenxơ và đại số đứng sau nó có trong math3:A2, còn định lí nói rằng một bảng đối xứng có ba trục vuông góc với nhau có trong math3:A1. Ở đây mỗi tenxơ kết thúc bằng một chu kì, một lực hay một ứng suất mà bạn đo được.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết các đồng nhất thức vectơ bằng kí hiệu chỉ số với $\delta_{ij}$, $\varepsilon_{ijk}$ và quy ước tổng, và chứng minh chúng trong vài dòng;
- đổi các thành phần của một vectơ và của một tenxơ hạng 2 khi các trục quay, và kiểm tra xem một bảng số có phải là tenxơ không;
- tìm tenxơ quán tính của một vật, các trục chính của nó và mômen quán tính của nó quanh một trục bất kì;
- tìm lực trên một mặt bất kì qua một vật chịu ứng suất, và các ứng suất chính của nó;
- dùng độ dẫn điện và độ điện thẩm của một tinh thể, và những số của một tenxơ không phụ thuộc vào hệ trục;
- đo quán tính của một chiếc điện thoại treo trên hai sợi chỉ, và kiểm tra quy tắc $I_{\hat{n}} = \hat{\mathbf{n}}\cdot\mathsf{I}\,\hat{\mathbf{n}}$.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên năm công cụ của F3. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần của F3 mà câu đó chỉ ra.

::: check chk:tns-ready
1. Tính $(2, 1, 0)\times(0, 1, 3)$, và kiểm tra rằng kết quả vuông góc với cả hai vectơ. (F3, Chương 1, Tích có hướng)
2. Quay vectơ $(1, 0)$ một góc $30^\circ$ bằng ma trận của một phép quay, và kiểm tra rằng độ dài của nó vẫn bằng 1. (F3, Chương 10, Ma trận như những ánh xạ)
3. Tìm các giá trị riêng và các vectơ riêng của $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Các vectơ riêng hợp với nhau một góc bao nhiêu? (F3, Chương 11, Các ma trận đối xứng)
4. Tìm rôta của dòng nước $\mathbf{v} = (-\omega y, \omega x, 0)$ quay như một vật rắn. (F3, Chương 6, Sự quay)
5. Một thanh mảnh khối lượng $m$, dài $a$, quay quanh một đường thẳng qua tâm và vuông góc với nó. Mômen quán tính của nó bằng bao nhiêu? Với một tấm chữ nhật $a$ nhân $b$, quanh đường thẳng qua tâm song song với cạnh $b$, thì bằng bao nhiêu? (F3, Chương 11, Phân tử và vật rắn)
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi ra câu trả lời của bạn cho câu hỏi sau về @fig:tns-predict. Một khối lập phương bằng gỗ cạnh \qty{5.0}{cm} treo trên hai sợi chỉ của @fig:tns-opening. Lần lượt cho thẳng đứng đường thẳng qua tâm hai mặt đối diện, đường chéo của một mặt, và đường chéo nối một đỉnh với đỉnh đối diện. Quanh đường nào trong ba đường ấy khối lập phương xoay chậm nhất? @exr:tns-predict-check trả lời câu này bằng số.

::: figure fig:tns-predict {fig=f4-12-predict width=0.8}
Một khối lập phương bằng gỗ cạnh \qty{5.0}{cm} treo trên hai sợi chỉ, với ba đường thẳng qua tâm có thể đặt thẳng đứng (nét đứt). (a) Đường thẳng qua tâm hai mặt đối diện. (b) Đường chéo của một mặt. (c) Đường chéo nối một đỉnh với đỉnh đối diện.
:::
