---
title: Vì sao một chiếc xích đu dừng lại
source: content/M2-oscillations-and-waves/02-damping/01-dmp-decay.md
source_hash: "4855a0b9"
translator: agent
reviewed_by: ""
---

Trong Chương 1, lực duy nhất tác dụng lên vật là lực của lò xo, và năng lượng $\tfrac12 kA^2$ giữ nguyên mãi mãi. Không có dao động tử thật nào như vậy. Một chiếc xích đu cọ xát ở các móc treo và đẩy không khí sang hai bên. Một dây đàn guitar làm cong mặt gỗ của cây đàn, và mặt gỗ đẩy không khí. Thân một chiếc ô tô bơm dầu qua các lỗ nhỏ trong giảm xóc của nó. Mỗi lực này đều chống lại chuyển động, nên nó lấy năng lượng ra khỏi dao động. Sự mất năng lượng của một dao động cho những lực như thế được gọi là **sự tắt dần**.

## Bản ghi của một sự tắt dần

Hãy quan sát một chiếc xích đu sau lần đẩy cuối, và ghi lại biên độ của mỗi lần đưa, tức là góc lớn nhất mà nó đạt tới ở một phía. @fig:dmp-swing-peaks cho thấy một bản ghi như vậy trông thế nào khi mỗi lần đưa giữ lại cùng một tỉ lệ biên độ của lần đưa trước. Ở đây tỉ lệ đó là 0,933, nên biên độ giảm một nửa sau 10 lần đưa, lại giảm một nửa sau 10 lần tiếp theo, và còn một phần tám sau 30 lần.

::: figure fig:dmp-swing-peaks {fig=m2-02-swing-peaks width=1}
Biên độ của một chiếc xích đu giữ lại cùng một tỉ lệ, 0,933, biên độ của nó trong mỗi lần đưa, tính từ quy tắc đó. (a) Biên độ $A_n$ của lần đưa thứ $n$, tính theo phần của lần đầu: nó giảm một nửa sau mỗi 10 lần đưa. (b) Cũng những điểm đó trên thang logarit nằm trên một đường thẳng.
:::

Một đại lượng giảm cùng một tỉ lệ sau mỗi khoảng thời gian bằng nhau thì giảm [theo hàm mũ]{.idx key="tắt dần theo hàm mũ"}, như điện tích của một tụ điện hay số hạt nhân của một mẫu phóng xạ. Trên [thang logarit]{.idx}, một hàm mũ là một đường thẳng, @fig:dmp-swing-peaks(b). Vì thế phép thử đầu tiên cho một bản ghi tắt dần là vẽ logarit của biên độ theo thời gian. Một đường thẳng cho biết dao động tử mất một tỉ lệ cố định biên độ trong mỗi lần đưa. Một đường cong cho biết không phải vậy, và @sec:dmp-friction-laws xem xét các lực làm nó cong.

## Lực nào lấy năng lượng đi?

M1, Chương 4, đã đưa ra hai định luật cho lực cản của chất lưu lên một vật (@mod:drag). [Lực cản bậc nhất]{.idx key="lực cản!bậc nhất"}, $F = bv$, đúng cho một vật nhỏ chuyển động chậm trong một chất lưu nhớt. [Lực cản bậc hai]{.idx key="lực cản!bậc hai"}, $F = \tfrac12 C_\mathrm{D}\rho A v^2$, đúng cho một vật lớn chuyển động nhanh. [Số Reynolds]{.idx key="số Reynolds"} $\mathrm{Re} = \rho v d/\eta$ cho biết định luật nào áp dụng. Một đứa trẻ trên xích đu chuyển động với tốc độ khoảng $\qty{2}{m/s}$ ở điểm thấp nhất, và với $d \approx \qty{0.4}{m}$ trong không khí thì $\mathrm{Re} \approx 5 \times 10^4$. Giá trị đó nằm sâu trong vùng của lực cản bậc hai. Một quả bóng 1 cm dao động với tốc độ $\qty{10}{cm/s}$ có $\mathrm{Re} \approx 70$, nằm giữa hai định luật. Ngay cả với quả bóng đó, @fig:stokes-vs-quadratic cho thấy lực cản bậc hai đã là lực lớn hơn trong hai lực khi tốc độ trên $\qty{7.7}{cm/s}$.

Như vậy lực cản của không khí lên một vật dao động hiếm khi tỉ lệ bậc nhất với tốc độ. Dù vậy, trong chương này ta lấy một lực cản tỉ lệ với vận tốc,
$$ F = -bv , $$ {#eq:dmp-linear-drag}
vì ba lí do. Thứ nhất, một số sự mất năng lượng thật tuân theo nó. Một vật chuyển động chậm trong dầu hay mật ong chịu lực cản bậc nhất. Một [tấm đồng chuyển động qua một nam châm]{.idx key="phanh dòng điện xoáy"} chịu một lực hãm tỉ lệ với tốc độ của nó khi tốc độ nhỏ, do các dòng điện mà chuyển động gây ra trong tấm. Một điện trở trong mạch điện lấy năng lượng với tốc độ tỉ lệ với bình phương cường độ dòng điện, như lực cản bậc nhất với bình phương tốc độ. E1, Chương 11, dùng chương này vì lí do đó. Giảm xóc của ô tô được chế tạo để cho một lực tăng gần như tỉ lệ bậc nhất với tốc độ của pít-tông [@slaski2011]. Thứ hai, một lực bậc nhất theo $v$ giữ cho phương trình chuyển động tuyến tính, và ta có thể giải nó chính xác. Thứ ba, nhiều sự mất năng lượng yếu thuộc loại khác, như nội ma sát của một dây đàn, tác dụng trung bình qua mỗi chu kì giống như một lực cản bậc nhất, như @sec:dmp-energy-q cho thấy.

Mô hình này có một phép thử mà bạn có thể làm. Sự tắt dần bậc nhất làm biên độ giảm cùng một tỉ lệ sau mỗi lần đưa, như trong @fig:dmp-swing-peaks. Ma sát ở trục quay và lực cản bậc hai thì không, và @lab:dmp-pendulum-decay dùng sự khác biệt đó để phân biệt chúng trong một con lắc thật.

::: check chk:dmp-decay
1. Một chiếc xích đu giữ lại 0,90 biên độ của nó trong mỗi lần đưa. Sau 5 lần đưa, còn lại bao nhiêu phần của biên độ đầu?
2. Một quả nặng con lắc đường kính $\qty{2}{cm}$ chuyển động với tốc độ $\qty{0.3}{m/s}$ trong không khí, với $\rho = \qty{1.2}{kg/m^3}$ và $\eta = \qty{1.8e-5}{Pa s}$. Tìm số Reynolds của nó. Định luật lực cản nào gần đúng hơn?
3. Một đồ thị $\ln A$ theo số thứ tự lần đưa cong xuống mỗi lúc một dốc hơn. Dao động tử mất một tỉ lệ biên độ lớn hơn hay nhỏ hơn trong mỗi lần đưa khi nó chậm dần?
:::
