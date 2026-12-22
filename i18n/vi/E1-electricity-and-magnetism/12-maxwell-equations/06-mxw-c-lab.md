---
title: "Thực hành: tốc độ ánh sáng trên bàn học"
source: content/E1-electricity-and-magnetism/12-maxwell-equations/06-mxw-c-lab.md
source_hash: "c8dbef66"
translator: agent:m1ch12
reviewed_by: ""
---

Weber và Kohlrausch tìm $1/\sqrt{\mu_0\varepsilon_0}$ từ một điện tích được đo theo hai cách. Nếu đã làm hai bài thực hành của tập này, bạn cũng đã đo nó rồi, có lẽ mà không để ý. Tụ điện lá nhôm của Chương 5 cho $\varepsilon_0$ từ một điện dung, và các cuộn dây của Chương 8 cho $\mu_0$ từ một từ trường hoặc một lực. Không bài nào dùng ánh sáng, và không bài nào đo một tốc độ. Ghép hai kết quả lại, ta được một tốc độ.

::: lab lab:mxw-speed-of-light (Tốc độ ánh sáng từ hai bài thực hành trên bàn) {kind=home kit=maker}
*Dụng cụ.* Kết quả $\varepsilon_0$ của bạn từ tụ điện lá nhôm (@lab:cap-epsilon0), kèm độ bất định của nó. Kết quả $\mu_0$ của bạn từ từ trường của một cuộn dây (@lab:bsv-coil-field) hoặc từ cân cuộn dây (@lab:bsv-coil-balance), cũng kèm độ bất định. Một máy tính bỏ túi. @fig:mxw-lab-setup nhắc lại hai cách bố trí.

*Các bước.*

1. Ghi lại $\varepsilon_0$ và độ bất định tương đối của nó $u_\varepsilon = \delta\varepsilon_0/\varepsilon_0$.
2. Ghi lại $\mu_0$ và độ bất định tương đối của nó $u_\mu = \delta\mu_0/\mu_0$.
3. Tính $c_\text{lab} = 1/\sqrt{\mu_0\varepsilon_0}$.
4. Tính độ bất định tương đối của $c_\text{lab}$ bằng @eq:mxw-c-uncertainty ở dưới, rồi tính $\delta c_\text{lab}$.
5. So sánh $c_\text{lab}$ với giá trị chính xác $\const[full]{c}$: chúng cách nhau bao nhiêu lần độ bất định?

::: safety
Bài thực hành này không dùng dụng cụ riêng nào. Nếu bạn làm lại hai phép đo, hãy theo các lưu ý an toàn của các bài thực hành ở Chương 5 và Chương 8.
:::
:::

::: figure fig:mxw-lab-setup {fig=e1-12-lab-setup width=1}
Hai bài thực hành trên bàn, vẽ dưới dạng sơ đồ và không theo tỉ lệ. (a) Tụ điện lá nhôm của Chương 5: các miếng chêm gồm $N$ tờ giấy tạo khe $d = Nt$, và một đồng hồ đo $C$; hệ số góc của đường khớp cho $\varepsilon_0$. (b) Cuộn dây của Chương 8: một điện thoại trên trục đo từ trường ở khoảng cách $z$, và một ampe kế đo dòng điện; phép khớp cho $\mu_0$.
:::

## Sự lan truyền của độ bất định

Bạn biết tốc độ này chính xác đến đâu? Nó phụ thuộc vào hai đại lượng đầu vào qua các lũy thừa, $c_\text{lab} = \varepsilon_0^{-1/2}\mu_0^{-1/2}$. Với một tích các lũy thừa, độ bất định tương đối của kết quả suy ra từ độ bất định tương đối của các đầu vào. Ta dùng [phương pháp delta]{.idx} của thống kê (math3:P2, Chương 2).

::: derivation der:mxw-c-uncertainty (Độ bất định của tốc độ)
Lấy logarit: $\ln c_\text{lab} = -\tfrac12\ln\varepsilon_0 - \tfrac12\ln\mu_0$. Một thay đổi nhỏ $\delta\varepsilon_0$ làm $\ln\varepsilon_0$ thay đổi $\delta\varepsilon_0/\varepsilon_0$, nên nó làm $\ln c_\text{lab}$, tức là thay đổi tương đối của $c_\text{lab}$, thay đổi $-\tfrac12 u_\varepsilon$. Tương tự, $\delta\mu_0$ làm nó thay đổi $-\tfrac12 u_\mu$. Hai bài thực hành tách biệt nhau, nên sai số của chúng độc lập, và các sai số độc lập cộng theo bình phương:
$$ \frac{\delta c_\text{lab}}{c_\text{lab}} = \frac12\sqrt{u_\varepsilon^2 + u_\mu^2} . $$ {#eq:mxw-c-uncertainty}
Căn bậc hai làm mỗi độ bất định tương đối giảm một nửa. Vậy tốc độ được biết chính xác hơn các đầu vào: nếu mỗi đầu vào có độ bất định 4 phần trăm thì tốc độ có độ bất định 2,8 phần trăm.
:::

::: lean der:mxw-c-uncertainty
Lean kiểm tra phép suy ra này với $\varepsilon_0 > 0$ và $\mu_0 > 0$, với $c_\text{lab} = 1/\sqrt{\varepsilon_0\mu_0}$. Nó chỉ ra logarit của bước đầu, và tính các đạo hàm của $c_\text{lab}$ theo $\varepsilon_0$ và theo $\mu_0$. Từ đó nó chỉ ra rằng một thay đổi tương đối của mỗi đầu vào cho thay đổi bằng $-\tfrac12$ lần thay đổi đó ở $c_\text{lab}$. Nó cũng chỉ ra $\sqrt{(\tfrac12u_\varepsilon)^2 + (\tfrac12u_\mu)^2} = \tfrac12\sqrt{u_\varepsilon^2 + u_\mu^2}$. Quy tắc các sai số độc lập cộng theo bình phương là một giả thiết trong Lean.
:::

@fig:mxw-squares vẽ quy tắc này thành một tam giác vuông. Hai cạnh góc vuông là hai nửa, và cạnh huyền là kết quả, nên đầu vào lớn hơn quyết định phần lớn kết quả.

::: figure fig:mxw-squares {fig=e1-12-squares width=1}
@eq:mxw-c-uncertainty dưới dạng một tam giác vuông, tính bằng phần trăm và vẽ theo cùng một tỉ lệ. (a) Hai đầu vào bằng nhau: mỗi cạnh góc vuông góp phần như nhau. (b) Lá nhôm và cuộn dây của @ex:mxw-c-lab: cạnh góc vuông ngắn góp thêm rất ít, nên cạnh huyền gần bằng cạnh góc vuông dài.
:::

## Phân tích

Nếu bạn đã làm các bài thực hành, hãy dùng kết quả của chính bạn. Các giá trị dưới đây là kết quả mô phỏng của hai chương. Tụ điện lá nhôm cho hệ số góc $\varepsilon_0 = \qty{8.88e-12}{F/m}$. Với các sai số của ram giấy và lá nhôm, độ bất định của nó là 4,0 phần trăm; Chương 5 làm tròn kết quả thành $\qty{8.9(4)e-12}{F/m}$. Từ trường của cuộn dây cho $\mu_0 = \qty{1.253e-6}{T m/A}$ với 1,6 phần trăm, và cân cuộn dây cho $\mu_0 = \qty{1.262e-6}{T m/A}$ với 4,0 phần trăm.

::: example ex:mxw-c-lab (c từ lá nhôm và cuộn dây)
Dùng $\varepsilon_0 = \qty{8.88e-12}{F/m}$ với $u_\varepsilon = 0{,}040$ và $\mu_0 = \qty{1.253e-6}{T m/A}$ với $u_\mu = 0{,}016$.

*Tốc độ.* $\mu_0\varepsilon_0 = \qty{1.253e-6}{T m/A} \times \qty{8.88e-12}{F/m} = \qty{1.1127e-17}{s^2/m^2}$, nên
$$ c_\text{lab} = \frac{1}{\sqrt{\qty{1.1127e-17}{s^2/m^2}}} = \qty{2.998e8}{m/s} . $$
*Kiểm tra đơn vị.* $\mathrm{T\,m/A} \times \mathrm{F/m} = (\mathrm{N/(A\,m)})(\mathrm{m/A})(\mathrm{C/V})/\mathrm{m} = \mathrm{N\,C/(A^2\,V\,m)}$. Với $\mathrm{V} = \mathrm{N\,m/C}$ và $\mathrm{A} = \mathrm{C/s}$, đơn vị này là $\mathrm{s^2/m^2}$.

*Độ bất định.* Theo @eq:mxw-c-uncertainty, $\delta c/c = \tfrac12\sqrt{0{,}040^2 + 0{,}016^2} = 0{,}0215$, nên $\delta c = \qty{0.065e8}{m/s}$ và
$$ c_\text{lab} = \qty{3.00(6)e8}{m/s} . $$
*So sánh.* Giá trị chính xác nằm gọn trong một độ bất định. Sự trùng khớp rất sát của giá trị mô phỏng, chỉ vài phần triệu, là may mắn: phát biểu trung thực là "trong phạm vi 2 phần trăm". Nếu dùng cân cuộn dây, $c_\text{lab} = \qty{2.99(8)e8}{m/s}$, cũng phù hợp.
:::

@fig:mxw-lab-budget cho thấy tụ điện lá nhôm quyết định độ bất định: phần của nó lớn hơn phần của mỗi bài thực hành với cuộn dây. Muốn làm tốt hơn, hãy cải thiện $\varepsilon_0$ trước. Trong bài thực hành của Chương 5, khe giữa hai lá là điểm yếu, nên một miếng đệm dày hơn với độ dày đã biết, như một tấm kính, giúp ích nhiều nhất.

::: figure fig:mxw-lab-budget {fig=e1-12-lab-budget width=1}
(a) Độ bất định của $c_\text{lab}$ do đâu mà có: phần của mỗi đầu vào, bằng một nửa độ bất định tương đối của nó, và tổng cho mỗi cặp bài thực hành. (b) Hai kết quả thực hành cho $c$ và kết quả của Weber và Kohlrausch, kèm độ bất định, so với giá trị chính xác.
:::

Bạn đã tìm ra một tốc độ từ một điện dung và một từ trường hoặc một lực từ, gần giống như Weber và Kohlrausch tìm ra nó từ một điện tích. Nhưng ý nghĩa của một bài thực hành như vậy đã thay đổi. Từ năm 1983, mét được định nghĩa sao cho $c$ là chính xác, và từ năm 2019 điện tích nguyên tố cũng chính xác (@sec:bsv-parallel-wires). Vì vậy bây giờ $\mu_0$ được đo, và $\varepsilon_0 = 1/(\mu_0 c^2)$ suy ra từ nó. Bài thực hành của bạn giờ là một phép kiểm tra các phương trình Maxwell, vốn gắn tốc độ ánh sáng với hai hằng số của các lực, chứ không phải một phép đo $c$.

::: check chk:mxw-c-lab
1. $\varepsilon_0$ của bạn có độ bất định 6 phần trăm và $\mu_0$ của bạn có độ bất định 2 phần trăm. Độ bất định của $c_\text{lab}$ là bao nhiêu?
2. Một người bạn tìm được $\varepsilon_0$ lớn hơn 10 phần trăm và $\mu_0$ đúng. $c_\text{lab}$ của bạn ấy sai bao nhiêu phần trăm, và theo chiều nào?
3. Vì sao các sai số của $\varepsilon_0$ và $\mu_0$ cộng theo bình phương mà không cộng như các số thông thường?
:::
