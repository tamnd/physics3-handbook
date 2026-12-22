---
title: Tích phân chu tuyến
source: content/F4-mathematical-methods-for-physics-ii/02-contour/index.md
source_hash: "b982ae22"
translator: agent
reviewed_by: ""
---

Ánh sáng trắng đi qua một lăng kính thủy tinh rời khỏi nó thành một chùm màu xòe ra, với màu lam bị lệch nhiều hơn màu đỏ (@fig:ctr-opening). Chiết suất của thủy tinh với ánh sáng lam lớn hơn một chút so với ánh sáng đỏ, và nó tăng nhanh hơn khi màu tiến dần về phía tử ngoại. Trong vùng tử ngoại thủy tinh thôi trong suốt và hấp thụ ánh sáng. Hai sự kiện này gắn với nhau. Một vật liệu có chiết suất thay đổi theo tần số phải hấp thụ ở một tần số nào đó, và sự hấp thụ quyết định chiết suất thay đổi ra sao. Mối liên hệ đến từ tính nhân quả: các điện tích của một vật liệu không thể đáp lại một sóng ánh sáng trước khi sóng tới. Một sự đáp lại không bao giờ đến trước nguyên nhân của nó là một **đáp ứng nhân quả**.

::: figure fig:ctr-opening {fig=f4-02-opening width=1}
(a) Một lăng kính thủy tinh biến một tia ánh sáng trắng thành một chùm màu xòe ra; tia đỏ (màu nhấn) bị lệch ít hơn tia lam (màu mực). (b) Một môi trường mẫu có một vạch hấp thụ tại tần số góc $\omega_0$: chiết suất $n$ (màu mực) và hệ số tắt $\kappa$ (màu nhấn) theo $\omega/\omega_0$, tính từ đáp ứng @eq:ctr-opening-response với $\omega_\mathrm{p} = 0{,}6\,\omega_0$ và $\gamma = 0{,}05\,\omega_0$. Dưới vạch, $n$ tăng theo tần số, và $\kappa$ chỉ lớn ở gần vạch. (c) Hai cực điểm của đáp ứng trong mặt phẳng của một tần số phức, tại $\omega = \pm\omega_\mathrm{d} + i\gamma$ (chấm), cả hai ở nửa mặt phẳng trên.
:::

Một mô hình làm cho mối liên hệ này cụ thể. Mỗi điện tích của môi trường là một dao động tử tắt dần của F3, Chương 13, với tần số riêng $\omega_0$ và tốc độ tắt dần $\gamma$. Khi bị điện trường của một sóng ánh sáng dạng $e^{i\omega t}$ kích thích, nó đáp lại với thừa số
$$ \chi(\omega) = \frac{\omega_\mathrm{p}^2}{\omega_0^2 - \omega^2 + 2i\gamma\omega} , $$ {#eq:ctr-opening-response}
trong đó hằng số $\omega_\mathrm{p}$ đo số điện tích nhiều hay ít. Thừa số $\chi(\omega)$, tỉ số giữa sự đáp lại và lực đẩy ở mỗi tần số, là **hàm đáp ứng** của môi trường. Hình (b) của @fig:ctr-opening cho thấy chiết suất và sự hấp thụ suy ra từ $\chi$. Hình (c) cho thấy một điều mà đồ thị theo $\omega$ thực che khuất. Như một hàm của $\omega$ phức, $\chi$ giải tích ở mọi nơi trừ hai điểm, các cực điểm của nó, nơi mẫu số bằng không, và cả hai cực điểm nằm về cùng một phía của trục thực. Chương này chỉ ra rằng phía đó do tính nhân quả quyết định, và vị trí các cực điểm gắn chiết suất với sự hấp thụ.

Công cụ là tích phân của một hàm giải tích dọc theo một đường đi trong mặt phẳng phức. Quanh một đường đi kín tích phân bằng không, trừ khi đường đi bao quanh một điểm mà hàm tiến ra vô cùng. Khi đó tích phân bằng $2\pi i$ nhân với một số thuộc về điểm đó, thặng dư của nó. Hai sự kiện này tính được các tích phân thực mà các phương pháp của F3 khó giải, và chúng biến câu trả lời của một hệ trước một cú đẩy thành một mệnh đề về chỗ các cực điểm của đáp ứng nằm.

Chương này trước hết lấy tích phân dọc theo các đường đi và tìm khi nào tích phân không phụ thuộc vào đường đi (@sec:ctr-paths). Sau đó công thức Cauchy cho giá trị của một hàm giải tích bên trong một đường đi kín từ các giá trị của nó trên đường đi, và giá trị trung bình của một thế trên một đường tròn (@sec:ctr-cauchy-formula). Tiếp theo là các cực điểm và thặng dư của chúng (@sec:ctr-laurent), rồi định lí thặng dư, công cụ tính các tích phân thực bằng cách khép đường đi ở vô cùng (@sec:ctr-residues). Nửa sau của chương tìm các cực điểm của đáp ứng của một dao động tử (@sec:ctr-response), biến tính nhân quả thành các **hệ thức Kramers-Kronig**, hai tích phân cho chiết suất từ sự hấp thụ và sự hấp thụ từ chiết suất (@sec:ctr-kramers-kronig), và tính chiết suất của nước trong vùng khả kiến từ sự hấp thụ đo được của nó (@sec:ctr-water-lab).

Math 3.0 cho các chứng minh. Tích phân chu tuyến, định lí và công thức Cauchy, chuỗi Laurent và thặng dư có trong math3:N5, và phép biến đổi Hilbert, mà các hệ thức Kramers-Kronig dùng đến, có trong math3:N8. Ở đây mỗi kết quả đi kèm một hình hoặc một lập luận ngắn, và mỗi phương pháp kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- tính các tích phân dọc theo các đường đi trong mặt phẳng phức, và nói khi nào tích phân không phụ thuộc vào đường đi;
- dùng công thức tích phân Cauchy để tìm giá trị của một hàm giải tích từ các giá trị của nó trên một đường đi kín, và dùng quy tắc giá trị trung bình của một thế;
- tìm chuỗi Laurent và thặng dư của một hàm tại một cực điểm;
- tính các tích phân thực của vật lí bằng định lí thặng dư, khép đường đi ở vô cùng;
- đọc tính nhân quả của một đáp ứng từ nửa mặt phẳng chứa các cực điểm của nó, và suy ra các hệ thức Kramers-Kronig;
- tính chiết suất của nước trong vùng khả kiến từ sự hấp thụ đo được của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng các số phức của F3, Chương 1, chuỗi cấp số nhân của F3, Chương 2, các tích phân đường của F3, Chương 7, định lí Green của F3, Chương 8, và đạo hàm phức của Chương 1. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:ctr-ready
1. Viết đường tròn bán kính 2 quanh điểm $1 + i$ như một điểm chuyển động $z(t)$, $0 \le t \le 2\pi$, và tìm $\mathrm{d}z/\mathrm{d}t$. (F3, Chương 1, Số phức)
2. Tính tổng chuỗi cấp số nhân $1 + w + w^2 + \cdots$ với $|w| < 1$, và viết $1/(1 - z/2)$ thành một chuỗi lũy thừa. Chuỗi hội tụ với những $z$ nào? (F3, Chương 2, Chuỗi)
3. Tính tích phân đường của $\mathbf{F} = (-y, x)$ một vòng quanh đường tròn đơn vị, ngược chiều kim đồng hồ. (F3, Chương 7, Lưu số)
4. Tính cùng tích phân đó bằng định lí Green trong mặt phẳng. (F3, Chương 8, Định lí Stokes)
5. Tìm đạo hàm của $1/(z - 2)$. Hàm giải tích ở đâu? (Chương 1, Đạo hàm phức)
:::

## Dự đoán

::: figure fig:ctr-predict {fig=f4-02-predict width=0.8}
Ba đường đi kín, mỗi đường được đi một vòng ngược chiều kim đồng hồ: đường tròn đơn vị quanh $0$, hình vuông có các đỉnh $\pm 1 \pm i$ quanh $0$, và hình vuông có các đỉnh $2 \pm i$ và $4 \pm i$, để $0$ ở bên ngoài. Điểm $0$ (chấm), nơi $1/z$ tiến ra vô cùng.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:ctr-predict. @sec:ctr-paths tìm được rằng tích phân của $1/z$ một vòng quanh đường tròn đơn vị bằng $2\pi i$. Tích phân của $1/z$ một vòng quanh hình vuông bao quanh $0$ bằng bao nhiêu: lớn hơn, vì đường đi dài hơn, hay bằng như vậy? Và quanh hình vuông để $0$ ở bên ngoài thì bằng bao nhiêu? @ex:ctr-square trả lời câu hỏi thứ nhất, và @exr:ctr-predict-check trả lời câu hỏi thứ hai.
