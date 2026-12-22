---
title: Cảm ứng
source: content/E1-electricity-and-magnetism/10-faraday-law/01-far-induction.md
source_hash: "81ba0fdd"
translator: agent:m1ch07
reviewed_by: ""
---

Năm 1820, [Oersted]{.idx key="Oersted, Hans Christian"} phát hiện rằng một dòng điện làm quay kim la bàn: một dòng điện tạo ra một từ trường (Chương 7). Khi đó nhiều người đặt câu hỏi ngược lại. Nếu một dòng điện tạo ra một từ trường, thì một từ trường có thể tạo ra một dòng điện không? [Faraday]{.idx key="Faraday, Michael"} đã thử trong khoảng mười năm. Ông đặt những nam châm mạnh cạnh các cuộn dây, đặt dây dẫn cạnh những dây khác có dòng điện lớn, mà không thấy gì cả. Một từ trường không đổi, dù mạnh tới đâu, cũng không tạo ra dòng điện trong một dây dẫn đứng yên. Năm 1831 ông tìm ra câu trả lời: từ trường phải biến thiên.

## Các thí nghiệm của Faraday

Ngày 29 tháng 8 năm 1831, Faraday quấn hai cuộn dây cách điện lên một vòng sắt non, @fig:far-faraday-ring. Cuộn A có thể nối với một bộ pin. Hai đầu cuộn B được nối bằng một dây dài chạy ngang qua phía trên một kim nam châm, dùng làm đồng hồ đo của ông: một dòng điện trong dây làm quay kim. Khi ông đóng khóa và một dòng điện bắt đầu chạy trong A, kim lệch đi, rồi trở về đứng yên. Trong khi dòng điện trong A không đổi, kim đứng yên. Khi ông mở khóa, kim lệch về phía kia rồi lại trở về. Một dòng điện không đổi trong A không tác động gì lên B. Chỉ lúc dòng điện bắt đầu và lúc nó kết thúc mới có tác động.

::: figure fig:far-faraday-ring {fig=e1-10-faraday-ring width=0.8}
Vòng sắt của Faraday năm 1831 (theo hình vẽ của ông, không theo tỉ lệ). Hai cuộn dây, A và B, được quấn ở hai phía đối diện của một vòng sắt non. Cuộn A nối với một bộ pin qua một khóa. Hai đầu cuộn B nối với một dây dài chạy ngang qua phía trên một kim nam châm. Khi khóa đóng hoặc mở, kim lệch đi rồi trở về; trong khi một dòng điện không đổi chạy trong A, kim đứng yên.
:::

Vòng sắt dẫn từ trường của cuộn A vòng tới cuộn B. Vậy thí nghiệm nói rằng một sự biến thiên của từ trường trong cuộn B đẩy một dòng điện chạy trong B, còn một từ trường không đổi thì không. Sáu tuần sau, ngày 17 tháng 10, Faraday kiểm tra ý tưởng này mà không cần bộ pin: ông đẩy một thanh nam châm vào một cuộn dây nối với một đồng hồ đo, @fig:far-magnet-coil.

::: figure fig:far-magnet-coil {fig=e1-10-magnet-coil width=1 interactive=flux-coil}
Một nam châm và một cuộn dây nối với một đồng hồ đo. (a) Nam châm chuyển động về phía cuộn dây: kim lệch về một phía. (b) Nam châm đứng yên trong cuộn dây: không có dòng điện. (c) Nam châm chuyển động ra xa: kim lệch về phía kia. Chỉ sự biến thiên của từ trường qua cuộn dây là quan trọng, chứ không phải bản thân từ trường.
:::

::: experiment xp:far-faraday-1831 (Các thí nghiệm của Faraday năm 1831)
Faraday báo cáo các thí nghiệm của ông từ tháng 8 tới tháng 11 năm 1831 trong loạt bài thứ nhất của *Experimental Researches in Electricity*, được đọc trước Hội Hoàng gia ngày 24 tháng 11 năm 1831 [@faraday1832]. Với vòng sắt, ông thấy kim lệch khi dòng điện trong cuộn thứ nhất bắt đầu hoặc ngừng, và không lệch khi dòng điện không đổi. Với một thanh nam châm và một cuộn dây quấn trên một ống giấy, ông thấy kim lệch khi nam châm đi vào và lệch về phía kia khi nó đi ra. Ông không thấy kim lệch khi nam châm nằm yên trong cuộn dây. Mỗi lần lệch lớn hơn khi nam châm chuyển động nhanh hơn. Ông cũng quay một [đĩa đồng]{.idx key="đĩa Faraday"} giữa hai cực của một nam châm và lấy được một dòng điện không đổi từ trục và vành của đĩa: máy phát điện đầu tiên. Ở Albany, New York, [Joseph Henry]{.idx key="Henry, Joseph"} tìm ra cùng những hiệu ứng đó vào khoảng cùng thời gian, và công bố chúng năm 1832.
:::

Các thí nghiệm cho ba kết quả. Một dòng điện chạy trong một mạch kín khi từ trường qua mạch biến thiên. Chiều của dòng điện phụ thuộc vào việc từ trường tăng hay giảm. Và một sự biến thiên nhanh hơn cho một dòng điện lớn hơn. Cái gì làm từ trường biến thiên không quan trọng: một dòng điện bắt đầu chạy, một nam châm chuyển động, hay một cuộn dây chuyển động qua một nam châm đứng yên. Một dòng điện được tạo ra theo cách này là một dòng điện cảm ứng, và hiệu ứng này là **cảm ứng điện từ**.

Muốn có dòng điện trong một mạch kín, phải có cái gì đó đẩy các điện tích chạy quanh mạch. Với một bộ pin, Chương 6 đo tác dụng đẩy này bằng suất điện động: công mà bộ pin thực hiện lên mỗi culông điện tích đi qua nó. Tương tự, suất điện động $\mathcal{E}$ của một vòng kín là công thực hiện lên mỗi culông điện tích bởi các lực đẩy nó đi một vòng quanh mạch. Đơn vị của nó là vôn. Một dòng điện cảm ứng là dấu hiệu của một [suất điện động cảm ứng]{.idx key="suất điện động!cảm ứng"}. Nếu vòng có điện trở $R$, dòng điện là $I = \mathcal{E}/R$. Nếu vòng bị cắt hở, không có dòng điện chạy, nhưng suất điện động vẫn còn đó, và một vôn kế mắc qua chỗ hở đo được nó.

## Từ thông

Chính xác thì cái gì phải biến thiên? Faraday mô tả điều này bằng các [đường sức]{.idx} của ông: suất điện động trong một vòng phụ thuộc vào tốc độ biến thiên của số đường sức đi qua vòng. Ngày nay ta viết số đường sức dưới dạng một thông lượng, như với điện trường ở Chương 3.

::: definition def:far-flux (Từ thông)
Cho $S$ là một mặt có vectơ pháp tuyến đơn vị $\hat{\mathbf{n}}$ tại mỗi điểm. Từ thông qua $S$ là
$$ \Phi_B = \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:far-flux}
Với một mặt phẳng diện tích $A$ trong một từ trường đều, có pháp tuyến hợp góc $\theta$ với $\mathbf{B}$,
$$ \Phi_B = BA\cos\theta . $$ {#eq:far-flux-flat}
Đơn vị của từ thông là [vêbe]{.idx}, $\qty{1}{Wb} = \qty{1}{T m^2}$.
:::

Đây là **từ thông**, @fig:far-flux-def. Nó được xây dựng giống như thông lượng điện của @def:gau-flux, với $\mathbf{B}$ thay cho $\mathbf{E}$. Nó lớn nhất khi từ trường cắt mặt theo góc vuông ($\theta = 0$), và bằng không khi từ trường nằm trong mặt ($\theta = 90^\circ$). Dấu của nó phụ thuộc vào cách chọn $\hat{\mathbf{n}}$. Một từ trường $\qty{0.20}{T}$, cỡ từ trường gần mặt của một nam châm nhỏ mạnh, cắt vuông góc qua một đồng xu diện tích $\qty{4.0}{cm^2}$ cho từ thông $\qty{0.20}{T} \times \qty{4.0e-4}{m^2} = \qty{8.0e-5}{Wb}$.

::: figure fig:far-flux-def {fig=e1-10-flux-def width=0.8}
Từ thông qua một mặt phẳng diện tích $A$ trong một từ trường đều. Vectơ pháp tuyến đơn vị $\hat{\mathbf{n}}$ hợp góc $\theta$ với $\mathbf{B}$. Chỉ phần $B\cos\theta$ của từ trường cắt qua mặt, nên $\Phi_B = BA\cos\theta$.
:::

Một vòng dây là biên của nhiều mặt: một mặt phẳng, và cả bất kì mặt cong nào, như một màng xà phòng mà bạn thổi thành bong bóng. Mặt nào cho từ thông qua vòng? Các đường $\mathbf{B}$ không bao giờ bắt đầu hay kết thúc: từ thông đi ra khỏi mọi mặt kín bằng không (@eq:bsv-gauss-b). Hai mặt có cùng biên ghép lại thành một mặt kín. Mọi đường sức đi vào qua mặt này đều đi ra qua mặt kia, nên hai mặt có cùng từ thông. Do đó từ thông qua một vòng như nhau với mọi mặt nhận vòng làm biên, và ta có thể chọn mặt đơn giản nhất.

@eq:far-flux-flat cho thấy ba cách làm biến thiên từ thông qua một vòng: thay đổi $B$, thay đổi $A$, hoặc thay đổi $\theta$. @fig:far-flux-ways cho thấy từng cách. Trong [vòng sắt của Faraday]{.idx}, từ trường biến thiên. Với nam châm và cuộn dây của @fig:far-magnet-coil, từ trường qua cuộn dây biến thiên vì nam châm chuyển động. Một vòng giãn ra hoặc quay trong một từ trường không đổi cũng làm từ thông của nó biến thiên, và @sec:far-motional cho thấy nó có một suất điện động theo cùng cách đó.

::: figure fig:far-flux-ways {fig=e1-10-flux-ways width=1}
Ba cách làm biến thiên từ thông qua một vòng. (a) Từ trường biến thiên: dòng điện trong một nam châm điện hay một cuộn dây ở gần tăng lên. (b) Diện tích biến thiên: một cạnh của vòng trượt đi. (c) Góc biến thiên: vòng quay trong từ trường. Mỗi cách đều cho một suất điện động theo định luật Faraday.
:::

## Định luật

Các phép đo của Faraday, và mọi phép đo sau này, đều phù hợp với một quy tắc. Nó được gọi là định luật Faraday, dù dấu của nó là nhờ Lenz và dạng của nó là nhờ [Neumann]{.idx key="Neumann, Franz"} và [Maxwell]{.idx key="Maxwell, James Clerk"}.

::: law law:far-faraday (Định luật Faraday) {evidence=xp:far-faraday-1831 lean="none: một định luật thực nghiệm; bằng chứng là các thí nghiệm của mục này và mọi máy phát điện và máy biến áp"}
Suất điện động quanh một vòng kín bằng trừ tốc độ biến thiên của từ thông qua vòng:
$$ \mathcal{E} = -\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} . $$ {#eq:far-faraday}
Chiều dương quanh vòng và pháp tuyến $\hat{\mathbf{n}}$ của mặt đi cùng nhau theo quy tắc bàn tay phải.
:::

Đây là **định luật Faraday**. Nó không nói gì về nguyên nhân của sự biến thiên. Một nam châm chuyển động, một dòng điện biến thiên và một vòng quay đều tuân theo cùng một định luật.

Hãy kiểm tra đơn vị. Từ lực từ $F = qvB$, $\qty{1}{T} = \qty{1}{N s/(C m)}$ (@eq:mag-tesla). Vậy $\qty{1}{Wb/s} = \qty{1}{T m^2/s} = \qty{1}{N m/C} = \qty{1}{J/C} = \qty{1}{V}$. Một từ thông biến thiên một vêbe mỗi giây cho một vôn.

Một cuộn dây $N$ vòng là $N$ vòng mắc nối tiếp. Cùng một từ thông $\Phi_B$ đi qua mỗi vòng, và suất điện động của các vòng cộng lại:
$$ \mathcal{E} = -N\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} . $$ {#eq:far-faraday-n}
Tích $N\Phi_B$ là [từ thông móc vòng]{.idx} của cuộn dây. Đó là lí do các cuộn dây thực tế có nhiều vòng: suất điện động tăng tỉ lệ với $N$.

Bạn đẩy nam châm vào cuộn dây nhanh gấp đôi thì suất điện động lớn gấp đôi, nhưng chỉ kéo dài một nửa thời gian. Để thấy đại lượng nào không đổi, ta lấy tích phân @eq:far-faraday-n theo thời gian từ $t_1$ tới $t_2$:
$$ \int_{t_1}^{t_2} \mathcal{E}\,\mathrm{d}t = -N\left[\Phi_B(t_2) - \Phi_B(t_1)\right] . $$ {#eq:far-pulse}
Diện tích dưới đồ thị suất điện động theo thời gian chỉ phụ thuộc vào độ biến thiên của từ thông, không phụ thuộc vào việc nó xảy ra nhanh hay chậm. Một sự biến thiên nhanh cho một suất điện động lớn trong một thời gian ngắn, và một sự biến thiên chậm cho một suất điện động nhỏ trong một thời gian dài. Mỗi lần lệch của kim Faraday chính là một phép đo diện tích này: kim lệch xa bao nhiêu là do điện tích đi qua, $\int I\,\mathrm{d}t$, quyết định, và với $I = \mathcal{E}/R$ điện tích đó là $N\Delta\Phi_B/R$. Điều này đúng khi sự biến thiên đã xong trước khi kim kịp quay đi xa. Nếu sự biến thiên chậm hơn, kim lệch ít hơn, như Faraday đã thấy.

::: example ex:far-coil (Một nam châm được đẩy vào một cuộn dây)
Một cuộn dây có $N = 100$ vòng bán kính $\qty{1.0}{cm}$. Bạn đẩy một nam châm neodymi nhỏ từ xa vào giữa cuộn dây trong $\Delta t = \qty{0.10}{s}$. Chương 8 tính từ trường của một nam châm nhỏ. Ở đây ta lấy kết quả: khi nam châm của bài thực hành của chương này (một hình trụ đường kính $\qty{10}{mm}$ và dài $\qty{10}{mm}$) nằm ở giữa cuộn dây, từ thông qua mỗi vòng là $\Phi_B = \qty{5.0e-5}{Wb}$. Ở xa, từ thông bằng không. Suất điện động trung bình trong khi nam châm đi vào là bao nhiêu?

Theo @eq:far-pulse, suất điện động trung bình trong lúc đẩy bằng độ biến thiên của từ thông móc vòng chia cho thời gian. Độ lớn của nó là
$$ \frac{N\Phi_B}{\Delta t} = \frac{100 \times \qty{5.0e-5}{Wb}}{\qty{0.10}{s}} = \qty{0.050}{V} . $$
Nếu bạn kéo nam châm ra trong cùng thời gian đó, suất điện động trung bình có cùng độ lớn và dấu ngược lại. Nếu bạn thả rơi nam châm qua cuộn dây, nó đi qua trong vài phần trăm giây, và suất điện động lớn hơn nhiều, @fig:far-coil-pulse. Độ biến thiên của từ thông móc vòng, $N\Phi_B = \qty{5.0e-3}{Wb}$, như nhau trong cả hai trường hợp.
:::

::: figure fig:far-coil-pulse {fig=e1-10-coil-pulse width=1}
Nam châm của bài thực hành, có mômen \qty{0.80}{A m^2}, rơi qua một cuộn dây 100 vòng bán kính \qty{1.0}{cm} với vận tốc \qty{1.0}{m/s} (tính toán). (a) Từ thông móc vòng $N\Phi_B$ tăng tới \qty{5.0}{mWb} khi nam châm tới giữa cuộn dây, rồi lại giảm. (b) Suất điện động $\mathcal{E} = -N\,\mathrm{d}\Phi_B/\mathrm{d}t$ là một cặp xung trái dấu, mỗi xung có đỉnh \qty{0.43}{V}, ở \qty{5}{ms} trước và sau điểm giữa.
:::

@fig:far-coil-pulse cho thấy suất điện động của một nam châm rơi, tính từ từ trường của nam châm. Khi nam châm tới gần, từ thông tăng và suất điện động âm. Ở giữa cuộn dây, từ thông lớn nhất, nên tốc độ biến thiên của nó, và suất điện động, bằng không trong một khoảnh khắc. Khi nam châm rời đi, từ thông giảm và suất điện động dương. Hai xung có cùng diện tích, $\qty{5.0}{mWb} = \qty{5.0}{mV s}$, với dấu ngược nhau, đúng như @eq:far-pulse đòi hỏi. Mỗi xung rộng khoảng $\qty{10}{ms}$ ở nửa chiều cao, và đỉnh của nó, $\qty{0.43}{V}$, gấp khoảng chín lần suất điện động trung bình của lần đẩy chậm. Phần thứ hai của bài thực hành của chương này ghi lại những xung như vậy bằng một chiếc điện thoại.

## Dấu

Dấu trừ trong định luật Faraday cho biết chiều của suất điện động, nhưng chỉ sau khi ta đã chọn hai chiều. @fig:far-sign-rule cho thấy cách làm.

::: figure fig:far-sign-rule {fig=e1-10-sign-rule width=0.8}
Các dấu trong định luật Faraday. (a) Chọn một pháp tuyến $\hat{\mathbf{n}}$ của mặt. Chiều dương quanh biên của mặt đi cùng $\hat{\mathbf{n}}$ theo quy tắc bàn tay phải: với ngón cái dọc theo $\hat{\mathbf{n}}$, các ngón tay khum lại theo chiều dương. (b) Một từ trường dọc theo $\hat{\mathbf{n}}$ tăng lên, nên $\Phi_B$ tăng và $\mathcal{E}$ âm: dòng điện cảm ứng chạy ngược chiều dương, và từ trường của chính nó hướng ngược $\hat{\mathbf{n}}$.
:::

1. Chọn một pháp tuyến $\hat{\mathbf{n}}$ của một mặt nhận vòng làm biên. Phía nào cũng được.
2. Chiều dương quanh vòng đi cùng $\hat{\mathbf{n}}$ theo quy tắc bàn tay phải: chỉ ngón cái của bàn tay phải dọc theo $\hat{\mathbf{n}}$, và các ngón tay khum lại theo chiều dương.
3. Tính $\Phi_B$ với $\hat{\mathbf{n}}$ này, và $\mathcal{E} = -\mathrm{d}\Phi_B/\mathrm{d}t$.
4. Một $\mathcal{E}$ dương đẩy điện tích dương quanh vòng theo chiều dương. Một $\mathcal{E}$ âm đẩy nó theo chiều kia.

Cách chọn $\hat{\mathbf{n}}$ còn lại đổi dấu của $\Phi_B$ và cũng đảo chiều dương, nên dòng điện vẫn chạy theo cùng một chiều. Trong @fig:far-sign-rule(b), từ trường hướng dọc theo $\hat{\mathbf{n}}$ và tăng lên, nên $\mathrm{d}\Phi_B/\mathrm{d}t > 0$ và $\mathcal{E} < 0$. Dòng điện chạy ngược chiều dương. Theo quy tắc bàn tay phải của Chương 8, từ trường của dòng điện này hướng ngược $\hat{\mathbf{n}}$ bên trong vòng: ngược với từ trường đang tăng. @sec:far-lenz cho thấy điều này luôn đúng, và đưa ra một cách nhanh hơn để tìm chiều.

::: check chk:far-induction
1. Một vòng phẳng diện tích $\qty{0.020}{m^2}$ nằm trong một từ trường đều $\qty{0.30}{T}$. Pháp tuyến của nó hợp góc $60^\circ$ với từ trường. Tìm từ thông qua vòng.
2. Một cuộn dây 50 vòng có diện tích $\qty{4.0}{cm^2}$. Một từ trường dọc theo trục của nó tăng đều từ 0 tới $\qty{0.50}{T}$ trong $\qty{0.25}{s}$. Tìm độ lớn của suất điện động.
3. Một nam châm nằm yên bên trong một cuộn dây. Có suất điện động trong cuộn dây không? Giải thích bằng @eq:far-faraday.
4. Từ thông qua một vòng như nhau tại hai thời điểm $t_1$ và $t_2$, nhưng biến thiên ở giữa. Diện tích dưới đồ thị suất điện động theo thời gian từ $t_1$ tới $t_2$ bằng bao nhiêu?
:::
