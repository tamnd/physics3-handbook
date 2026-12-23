---
title: Chuỗi phân rã và cân bằng
source: content/Q1-modern-physics/07-radioactivity/04-dcy-chains.md
source_hash: "041048f5"
translator: agent
reviewed_by: ""
---

Urani 238 có chu kì bán rã 4,463 tỉ năm, còn radi 226 chỉ có chu kì bán rã 1600 năm [@kondev2021]. Vậy mà quặng urani nào cũng vẫn chứa radi, dù Trái Đất già hơn 1600 năm rất nhiều. Radi ngày nay không thể là phần còn sót lại từ khi Trái Đất mới hình thành. Nó phải liên tục được tạo ra, và đúng là như vậy. Radi là một mắt xích ở phần sau của **chuỗi phân rã** của urani, một dãy hạt nhân trong đó mỗi hạt nhân phân rã thành hạt nhân kế tiếp. Mục này giải chuỗi đơn giản nhất, gồm hạt nhân mẹ và hạt nhân con, và tìm hiểu vì sao hạt nhân con thường phân rã với tốc độ đúng bằng tốc độ nó được tạo ra.

## Hạt nhân mẹ và hạt nhân con

Giả sử hạt nhân mẹ có hằng số phóng xạ $\lambda_1$ phân rã thành hạt nhân con, và hạt nhân con cũng phóng xạ, với hằng số phóng xạ $\lambda_2$. Hạt nhân mẹ tuân theo định luật phóng xạ của @sec:dcy-decay-law. Số hạt nhân con tăng thêm một sau mỗi phân rã của hạt nhân mẹ và giảm đi một sau mỗi phân rã của chính nó:

$$
\frac{\mathrm{d}N_1}{\mathrm{d}t} = -\lambda_1 N_1, \qquad \frac{\mathrm{d}N_2}{\mathrm{d}t} = \lambda_1 N_1 - \lambda_2 N_2.
$$ {#eq:dcy-chain-rates}

Lúc đầu có $N_1(0)$ hạt nhân mẹ và chưa có hạt nhân con nào. Khi đó $N_1 = N_1(0)\,e^{-\lambda_1 t}$, và với $\lambda_1 \neq \lambda_2$, số hạt nhân con tăng lên rồi giảm xuống theo

$$
N_2(t) = N_1(0)\,\frac{\lambda_1}{\lambda_2 - \lambda_1}\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right).
$$ {#eq:dcy-bateman}

Lấy đạo hàm, bạn có thể kiểm tra rằng @eq:dcy-bateman là nghiệm của @eq:dcy-chain-rates và bằng không tại $t = 0$. Năm 1910, Bateman đã giải theo cách này chuỗi có độ dài bất kì [@bateman1910], và @eq:dcy-bateman là nghiệm đầu tiên trong số các nghiệm của ông. Máy dò thấy độ phóng xạ, nên ta chia độ phóng xạ của hạt nhân con $A_2 = \lambda_2 N_2$ cho độ phóng xạ của hạt nhân mẹ $A_1 = \lambda_1 N_1$:

$$
\frac{A_2}{A_1} = \frac{\lambda_2}{\lambda_2 - \lambda_1}\left(1 - e^{-(\lambda_2 - \lambda_1)t}\right).
$$ {#eq:dcy-activity-ratio}

Toàn bộ diễn biến của chuỗi hai hạt nhân nằm trong tỉ số này. Diễn biến ấy tuỳ thuộc vào việc hạt nhân nào trong hai hạt nhân sống lâu hơn.

::: figure fig:dcy-chain-ratios {fig=q1-07-chain-ratios width=1}
Hạt nhân mẹ và hạt nhân con theo @eq:dcy-bateman, với các chu kì bán rã của NUBASE2020 [@kondev2021]. Mỗi độ phóng xạ được chia cho độ phóng xạ của hạt nhân mẹ lúc đầu. (a) Cân bằng thế kỉ: radon 222 tích tụ dần trong nguồn radi được hàn kín. (b) Cân bằng nhất thời: bitmut 212 ổn định ở mức 1,105 lần độ phóng xạ của hạt nhân mẹ chì 212. (c) Không có cân bằng: poloni 210 sống lâu hơn hạt nhân mẹ bitmut 210.
:::

## Cân bằng thế kỉ và cân bằng nhất thời

Nếu hạt nhân mẹ sống lâu hơn hạt nhân con rất nhiều, $\lambda_1 \ll \lambda_2$, thì @eq:dcy-activity-ratio trở thành $A_2/A_1 = 1 - e^{-\lambda_2 t}$. Độ phóng xạ của hạt nhân con tăng theo chu kì bán rã của chính hạt nhân con, và sau vài chu kì bán rã thì bằng độ phóng xạ của hạt nhân mẹ. Khi đó hạt nhân con phân rã với tốc độ đúng bằng tốc độ nó được tạo ra. Trạng thái này là **cân bằng thế kỉ**, theo từ Latinh chỉ một thời kì dài, @fig:dcy-chain-ratios (a). Cân bằng chỉ giữ được khi hạt nhân con còn ở cùng hạt nhân mẹ. Nếu hạt nhân con là chất khí thoát ra ngoài, hoặc nhà hoá học tách hai chất ra, thì cân bằng bị phá vỡ, và sự tích tụ bắt đầu lại từ không.

::: example ex:dcy-radon-growth (Radon tích tụ trong nguồn radi)
Nguồn radi 226 được hàn kín trong ống thuỷ tinh không có chút radon nào. Sau một chu kì bán rã của radon, $\qty{3.8215}{d}$ [@kondev2021], và sau $\qty{30}{d}$, độ phóng xạ của radon 222 đạt bao nhiêu phần độ phóng xạ của radi?

Chu kì bán rã của radi, 1600 năm, gấp khoảng $153\,000$ lần chu kì bán rã của radon, nên $\lambda_1 \ll \lambda_2$ và $A_2/A_1 = 1 - e^{-\lambda_2 t}$. Sau một chu kì bán rã của radon, $e^{-\lambda_2 t} = 1/2$, nên độ phóng xạ của radon bằng một nửa độ phóng xạ của radi. Sau 30 ngày, $\lambda_2 t = 0{,}693147 \times 30/3{,}8215 = 5{,}441$, và $A_2/A_1 = 1 - e^{-5{,}441} = 0{,}9957$. Các bệnh viện từng hàn kín radi theo cách này và cứ vài tuần lại rút radon ra làm nguồn chữa bệnh.
:::

Ở cân bằng thế kỉ, $\lambda_1 N_1 = \lambda_2 N_2$, nên tỉ số giữa các số hạt nhân bằng tỉ số giữa các chu kì bán rã, $N_2/N_1 = t_{1/2,2}/t_{1/2,1}$. Thành viên sống ngắn thì hiếm, còn thành viên sống lâu thì nhiều.

::: example ex:dcy-radium-ore (Radi trong một tấn urani)
Trong quặng urani nằm yên hàng triệu năm, radi 226 ở cân bằng thế kỉ với urani 238. Quặng chứa bao nhiêu radi trong mỗi tấn urani 238? Dùng $t_{1/2} = \qty{4.463e9}{yr}$ cho urani 238, $\qty{1600}{yr}$ cho radi 226 [@kondev2021], và các khối lượng mol $\qty{238.05}{g/mol}$ và $\qty{226.03}{g/mol}$.

Tỉ số giữa các số hạt nhân là $N_{\mathrm{Ra}}/N_{\mathrm{U}} = 1600/(4{,}463 \times 10^{9}) = 3{,}585 \times 10^{-7}$. Tỉ số khối lượng còn phải nhân thêm với $226{,}03/238{,}05$, nên bằng $3{,}404 \times 10^{-7}$. Mỗi tấn urani 238 chứa $\qty{0.340}{g}$ radi. Marie và Pierre Curie đã phải xử lí hàng tấn bã quặng để thu được chưa tới một gam radi, và giờ bạn thấy vì sao.
:::

Nếu hạt nhân mẹ chỉ sống lâu gấp chừng mười lần hạt nhân con, chứ không phải hàng nghìn lần, thì số hạng hàm mũ trong @eq:dcy-activity-ratio vẫn tắt dần. Khi đó tỉ số ổn định ở $\lambda_2/(\lambda_2 - \lambda_1)$, lớn hơn 1 một chút, và cả hai độ phóng xạ cùng giảm theo chu kì bán rã của hạt nhân mẹ. Trạng thái này là *cân bằng nhất thời*. Chì 212, với $t_{1/2} = \qty{10.627}{h}$, và hạt nhân con của nó là bitmut 212, với $\qty{60.55}{min}$ [@kondev2021], cho thấy trạng thái này trên @fig:dcy-chain-ratios (b). Tỉ số ổn định ở $10{,}627/(10{,}627 - 1{,}0092) = 1{,}105$. Trên đường tới đó, độ phóng xạ của hạt nhân con cắt độ phóng xạ của hạt nhân mẹ đúng vào lúc số hạt nhân con lớn nhất. Thời điểm ấy suy ra từ $\mathrm{d}N_2/\mathrm{d}t = 0$:

$$
t_{\max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2 - \lambda_1}.
$$ {#eq:dcy-tmax}

Với chì 212 và bitmut 212, công thức này cho $\qty{3.79}{h}$.

Nếu hạt nhân con sống lâu hơn hạt nhân mẹ, $\lambda_2 < \lambda_1$, thì không có cân bằng. Hạt nhân mẹ mất hết trước, và hạt nhân con còn lại phân rã theo chu kì bán rã của chính nó. Bitmut 210, với $\qty{5.012}{d}$, sinh ra poloni 210, với $\qty{138.376}{d}$ [@kondev2021]. Theo @eq:dcy-tmax, lượng poloni lớn nhất ở thời điểm $\qty{24.9}{d}$, @fig:dcy-chain-ratios (c). Khi đó độ phóng xạ của poloni chỉ bằng 3,2 phần trăm độ phóng xạ ban đầu của bitmut, vì poloni phân rã rất chậm.

## Họ phóng xạ urani 238

Urani 238 không tới được hạt nhân bền chỉ trong một bước. Họ phóng xạ của nó có 14 thành viên phóng xạ, kể cả chính urani 238, và kết thúc ở chì 206, @fig:dcy-u238-series. Mỗi phân rã alpha làm $A$ giảm 4, còn mỗi phân rã beta giữ nguyên $A$. Số khối giảm từ 238 xuống 206, tức giảm 32, nên chuỗi có $32/4 = 8$ phân rã alpha. Các phân rã này làm $Z$ giảm 16, nhưng $Z$ chỉ giảm từ 92 xuống 82, tức giảm 10. Vậy chuỗi còn có 6 phân rã beta, mỗi phân rã làm $Z$ tăng 1.

::: figure fig:dcy-u238-series {fig=q1-07-u238-series width=1}
Họ phóng xạ urani 238 trên bảng các hạt nhân, với các chu kì bán rã của NUBASE2020 [@kondev2021]. Phân rã alpha đi xuống hai bậc và sang trái hai bậc, còn phân rã beta đi lên một bậc và sang trái một bậc. Protactini 234 xuất hiện trong chuỗi ở trạng thái kích thích, có chu kì bán rã $\qty{1.159}{min}$. Các nhánh phụ dưới 0,1 phần trăm được bỏ qua. Radon 222 là chất khí duy nhất.
:::

Trong quặng lâu năm, cả chuỗi ở cân bằng thế kỉ, vì urani 238 sống lâu hơn mọi thành viên khác. Khi đó mỗi thành viên trong 14 thành viên phóng xạ đều có cùng độ phóng xạ với urani 238 đứng đầu chuỗi. Một gam urani 238 có độ phóng xạ $\lambda N = \qty{12450}{Bq}$, nên trong quặng lâu năm, cả chuỗi cho $14 \times \qty{12450}{Bq} = \qty{1.74e5}{Bq}$ trên mỗi gam urani 238. Thori 232 và urani 235 đứng đầu hai họ phóng xạ tự nhiên khác, kết thúc ở chì 208 và chì 207.

## Radon trong nhà ở

Có một mắt xích của họ phóng xạ này khác hẳn các mắt xích còn lại. Radon 222 là khí hiếm, nên nó không ở yên tại nơi có hạt nhân mẹ radi. Đất đá ở đâu cũng chứa một ít urani, vài gam trong mỗi tấn, và do đó chứa một ít radi. Radon sinh ra từ radi ấy thấm lên qua đất, rồi vào nhà qua các vết nứt trên sàn và các khe hở quanh đường ống, @fig:dcy-radon-house. Ngôi nhà ấm hơn mặt đất sẽ hút không khí trong đất vào, giống như ống khói hút khí.

::: figure fig:dcy-radon-house {fig=q1-07-radon-house width=0.8}
Radon vào nhà như thế nào, hình phác không theo tỉ lệ. Khí này bốc lên từ radi trong lòng đất và đi vào ở những chỗ sàn nhà hở. Các hạt nhân con sống ngắn của nó là kim loại, bám vào bụi trong không khí của căn phòng.
:::

Bản thân radon được hít vào rồi phần lớn lại được thở ra. Các hạt nhân con của nó, poloni 218, chì 214, bitmut 214 và poloni 214, thì khác. Chúng là kim loại, bám vào bụi và vào niêm mạc phổi, rồi phân rã ngay tại đó trong vòng một giờ. Hai trong số chúng bắn hạt alpha vào các tế bào phổi. Tổ chức Y tế Thế giới khuyến nghị mức tham chiếu $\qty{100}{Bq/m^3}$ cho radon trong nhà ở [@who2009]. Mức này ứng với rất ít nguyên tử: $N = A/\lambda = \qty{100}{Bq} \times \qty{3.8215}{d} \times \qty{86400}{s/d}/0{,}693147 = 4{,}8 \times 10^{7}$ nguyên tử radon trong một mét khối không khí. Một quạt hút tốt đặt dưới sàn đưa được phần lớn các ngôi nhà xuống dưới mức này. @sec:dcy-dating so sánh liều do radon với các liều khác trong đời sống hằng ngày.

::: check chk:dcy-chains
1. Ở cân bằng thế kỉ, vì sao độ phóng xạ của hạt nhân mẹ và hạt nhân con bằng nhau, trong khi số hạt nhân của chúng thì không?
2. Một nhà hoá học tách radi ra khỏi quặng urani lâu năm. Trong một nghìn năm tiếp theo, độ phóng xạ của radi trong quặng thay đổi thế nào?
3. Từ thori 232 đến chì 208 có bao nhiêu phân rã alpha và bao nhiêu phân rã beta?
:::
