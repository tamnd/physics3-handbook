---
title: Đòn bẩy, dầm và gối đỡ
source: content/M1-mechanics/10-statics/03-levers-and-beams.md
source_hash: "637ab058"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy thử mở nắp một hộp sơn bằng ngón tay: nắp không nhúc nhích. Luồn đầu một chiếc tua vít xuống dưới nắp rồi ấn cán xuống, và chỉ cần đẩy nhẹ là nắp bật lên. Chiếc tua vít là một vật dài tựa trên một điểm, tức vành hộp. Tấm ván bắc qua suối, ván nhảy cầu và cẳng tay của bạn cũng là những vật dài trên một hay hai gối đỡ. Với tất cả các vật ấy, phương trình mômen lực làm phần lớn công việc. Mục này xét các trường hợp đó, và kết thúc bằng một trường hợp mà ba phương trình không còn đủ.

## Định luật đòn bẩy

Chiếc tua vít là một **đòn bẩy**: một thanh cứng quay quanh một điểm cố định, gọi là [điểm tựa]{.idx}. Ấn một đầu xuống với lực $F_1$ ở khoảng cách $d_1$ tính từ điểm tựa, thì đầu kia nâng vật với lực $F_2$ ở khoảng cách $d_2$. Lấy mômen lực đối với điểm tựa. Lực của điểm tựa không có cánh tay đòn đối với điểm đó, và nếu trọng lượng của thanh nhỏ hoặc đặt tại điểm tựa, thì chỉ còn lại hai mômen lực.

::: derivation der:lever-law (Định luật đòn bẩy)
Với một đòn bẩy đứng yên, khi các lực $F_1$ và $F_2$ vuông góc với thanh, phương trình mômen lực đối với điểm tựa là $F_1 d_1 - F_2 d_2 = 0$. Vậy
$$ F_1 d_1 = F_2 d_2 , \qquad \frac{F_2}{F_1} = \frac{d_1}{d_2} . $$ {#eq:lever-law}
Nếu các lực không vuông góc với thanh, $d_1$ và $d_2$ là các cánh tay đòn, tức khoảng cách từ điểm tựa đến giá của các lực.
:::

**Định luật đòn bẩy** là @eq:lever-law: các lực tác dụng lên một đòn bẩy đứng yên tỉ lệ nghịch với cánh tay đòn của chúng. Cánh tay đòn dài ở phía bạn và cánh tay đòn ngắn ở phía vật tạo ra một lực lớn lên vật. Nhưng đòn bẩy không cho ta lợi về công. Khi thanh quay một góc nhỏ, đầu của bạn đi được quãng đường gấp $d_1/d_2$ lần quãng đường của vật, nên công $F_1 d_1\,\Delta\theta$ mà bạn thực hiện bằng công $F_2 d_2\,\Delta\theta$ thực hiện lên vật.

@fig:lever-law cho thấy ba vị trí của điểm tựa. Ở cái [xà beng]{.idx} hay cái bập bênh, điểm tựa nằm giữa hai lực. Ở [xe cút kít]{.idx}, vật nằm giữa điểm tựa, tức trục bánh xe, và hai tay bạn, nên lực nâng của bạn nhỏ hơn trọng lượng của vật. Ở cái nhíp và ở cẳng tay bạn, lực tác dụng nằm giữa điểm tựa và vật, nên lực tác dụng lớn hơn trọng lượng của vật, và vật đi xa hơn và nhanh hơn điểm đặt lực.

::: figure fig:lever-law {fig=m1-10-lever-law width=1}
Ba đòn bẩy. (a) Một cái xà beng: điểm tựa nằm giữa lực tác dụng $F_1$ và tải $F_2$. (b) Một chiếc xe cút kít: vật nằm giữa điểm tựa, tức trục bánh xe, và lực tác dụng. (c) Cẳng tay: lực của cơ nằm giữa điểm tựa, tức khuỷu tay, và vật trong bàn tay. Trong mỗi hình nhỏ, các cánh tay đòn được vẽ theo một tỉ lệ và các lực theo một tỉ lệ khác, và $F_1 d_1 = F_2 d_2$. Các hình nhỏ (b) và (c) dùng các con số trong bài.
:::

Một chiếc xe cút kít chở $\qty{60}{kg}$ cát có trọng tâm ở phía trước trục bánh xe $\qty{0.40}{m}$, đo dọc theo mặt đất, và bạn cầm tay cầm cách trục $\qty{1.30}{m}$. Hai tay bạn nâng lên với lực $\qty{60}{kg} \times \const{g} \times \qty{0.40}{m}/\qty{1.30}{m} = \qty{181}{N}$, bằng trọng lượng của $\qty{18}{kg}$. Bánh xe chịu phần còn lại.

## Dầm trên hai gối đỡ

Dầm đặt trên hai gối đỡ có hai lực chưa biết, cả hai đều thẳng đứng khi các tải thẳng đứng. Hai phương trình mômen lực, mỗi phương trình đối với một gối đỡ, xác định hai lực này. Mỗi phương trình chỉ có một ẩn số, vì gối đỡ kia không có cánh tay đòn đối với điểm đó.

::: example ex:beam-two-loads (Dầm với hai tải)
Một cái dầm đồng chất của một cây cầu đi bộ dài $\qty{6.0}{m}$, có khối lượng $\qty{120}{kg}$, và đặt trên hai gối đỡ $A$ và $B$ ở hai đầu. Một chiếc xe đẩy $\qty{200}{kg}$ đứng cách $A$ một khoảng $\qty{1.5}{m}$, và một người $\qty{80}{kg}$ đứng cách $A$ một khoảng $\qty{4.0}{m}$, như trên @fig:beam-two-loads. Tìm lực của các gối đỡ.

*Ước lượng.* Tổng tải là $\qty{400}{kg}$, khoảng $\qty{3.9}{kN}$. Chiếc xe đẩy nặng ở gần $A$, nên $A$ chịu hơn một nửa.

*Lời giải.* Chọn trục $x$ dọc theo dầm, tính từ $A$. Các mômen lực đối với $A$, với chiều ngược chiều kim đồng hồ là dương, cho
$$ F_B \times \qty{6.0}{m} - (120 \times 3.0 + 200 \times 1.5 + 80 \times 4.0)\,\mathrm{kg\,m} \times g = 0 , $$
nên $F_B = \qty{163.3}{kg} \times \const{g} = \qty{1.60}{kN}$. Phương trình lực cho $F_A = \qty{400}{kg} \times \const{g} - F_B = \qty{2.32}{kN}$.

*Kiểm tra.* Các mômen lực đối với $B$: $-F_A \times \qty{6.0}{m} + (120 \times 3{,}0 + 200 \times 4{,}5 + 80 \times 2{,}0)\,\mathrm{kg\,m} \times g = (-13{,}93 + 13{,}93)\,\mathrm{kN\,m} = 0$.
:::

::: figure fig:beam-two-loads {fig=m1-10-beam-two-loads width=1}
(a) Một cái dầm trên hai gối đỡ ở hai đầu, với một chiếc xe đẩy và một người ở trên. (b) Giản đồ lực của dầm: trọng lượng của dầm tại điểm giữa, hai tải, và các lực $F_A$ và $F_B$ của các gối đỡ. Chiều dài các mũi tên được vẽ theo tỉ lệ.
:::

Các phương trình của @ex:beam-two-loads là tuyến tính đối với các ẩn số, cũng như mọi phương trình của tĩnh học khi hình dạng hình học cố định. Khi có nhiều vật và nhiều gối đỡ hơn, chúng tạo thành một hệ phương trình tuyến tính, mà các phương pháp của math3:A1, Chương 2 giải được.

Bây giờ cho một tải di chuyển. Một tấm ván dài $\qty{4.0}{m}$, nặng $\qty{30}{kg}$, đặt trên hai gối đỡ cách đầu trái $\qty{0.50}{m}$ và $\qty{3.00}{m}$, nên có $\qty{1.00}{m}$ ván nhô ra bên phải. Một người $\qty{60}{kg}$ đi dọc theo tấm ván. Các mômen lực đối với từng gối đỡ cho mỗi lực dưới dạng một hàm bậc nhất của vị trí $x$ của người, như @fig:beam-two-supports cho thấy. Khi người đi qua gối đỡ bên phải, lực của gối đỡ bên trái giảm. Nó bằng không tại
$$ x = \qty{3.00}{m} + \frac{\qty{30}{kg}}{\qty{60}{kg}} \times \qty{1.00}{m} = \qty{3.50}{m} . $$
Tại điểm này, các mômen lực của người và của tấm ván đối với gối đỡ bên phải triệt tiêu nhau. Trọng lượng của tấm ván đặt tại điểm giữa của nó, cách gối đỡ đó $\qty{1.00}{m}$ về bên trái, còn người ở bên phải gối đỡ đó một khoảng $x - \qty{3.00}{m}$. Quá điểm đó, gối đỡ bên trái sẽ phải kéo xuống, mà nó không thể làm được. Tấm ván lật quanh gối đỡ bên phải, và người ngã theo nó, khi còn cách đầu ván $\qty{0.50}{m}$.

::: figure fig:beam-two-supports {fig=m1-10-beam-two-supports width=1 interactive=beam-two-supports}
Một tấm ván $\qty{30}{kg}$ trên hai gối đỡ, với một người $\qty{60}{kg}$ ở vị trí $x$. (a) Tấm ván, với người ở ba vị trí. (b) Các lực $F_A$ và $F_B$ của các gối đỡ theo $x$. Chúng là các đường thẳng có tổng bằng hằng số $\qty{883}{N}$. $F_A$ bằng không tại $x = \qty{3.50}{m}$, nơi tấm ván bắt đầu lật. Trên trang web, bạn kéo người dọc theo tấm ván và theo dõi hai lực; quá $\qty{3.50}{m}$ thì tấm ván lật.
:::

## Dầm công xôn

Dầm chỉ được giữ ở một đầu là dầm [công xôn]{.idx}: ban công, kệ gắn tường, ván nhảy cầu. Nếu chỉ một gối đỡ giữ đầu dầm tại một điểm, dầm sẽ quay quanh điểm đó và rơi. Vì vậy chỗ giữ dầm công xôn phải tạo ra cả mômen lực. Ở ván nhảy cầu, việc này do hai gối đỡ đặt gần nhau đảm nhận: một bu lông ở đầu ván, kéo xuống, và một gối đỡ xa hơn một chút về phía trước, đẩy lên.

::: example ex:diving-board (Các lực tác dụng lên ván nhảy cầu)
Một tấm ván nhảy cầu đồng chất dài $\qty{4.0}{m}$, có khối lượng $\qty{30}{kg}$. Một bu lông giữ đầu sau của ván xuống, và một gối đỡ cách đầu sau $\qty{1.2}{m}$ đỡ ván lên. Một người nhảy cầu $\qty{60}{kg}$ đứng ở đầu trước, như trên @fig:cantilever (a). Tìm lực của bu lông và của gối đỡ.

*Lời giải.* Lấy mômen lực đối với gối đỡ, nơi lực hướng lên chưa biết tác dụng. Bu lông ở phía sau gối đỡ $\qty{1.2}{m}$, điểm giữa tấm ván ở phía trước $\qty{0.8}{m}$ và người nhảy ở phía trước $\qty{2.8}{m}$. Gọi $F_b$ là lực hướng xuống của bu lông:
$$ F_b \times \qty{1.2}{m} = (60 \times 2.8 + 30 \times 0.8)\,\mathrm{kg\,m} \times g , $$
nên $F_b = \qty{160}{kg} \times \const{g} = \qty{1.57}{kN}$, hướng xuống. Phương trình lực cho lực của gối đỡ: $F_s = F_b + \qty{90}{kg} \times \const{g} = \qty{250}{kg} \times \const{g} = \qty{2.45}{kN}$, hướng lên.

*Kiểm tra.* Gối đỡ chịu $\qty{2.45}{kN}$, gần gấp ba lần trọng lượng của người nhảy và tấm ván, $\qty{0.88}{kN}$. Đó là cái giá phải trả khi cánh tay đòn ngắn $\qty{1.2}{m}$ phải cân bằng với cánh tay đòn dài $\qty{2.8}{m}$.
:::

::: figure fig:cantilever {fig=m1-10-cantilever width=1}
(a) Một tấm ván nhảy cầu có một bu lông ở đầu sau và một gối đỡ ở phía trước bu lông $\qty{1.2}{m}$. Bu lông kéo xuống với lực $\qty{1.57}{kN}$ và gối đỡ đẩy lên với lực $\qty{2.45}{kN}$. (b) Một cái dầm nhẹ ngàm vào tường, với một tải $W$ ở đầu dầm, cách mặt tường $\qty{1.8}{m}$, và $\qty{0.6}{m}$ dầm nằm trong tường. Tường đẩy lên với lực $4W$ ở gần mặt tường và đẩy xuống với lực $3W$ ở đầu trong của dầm. Cùng nhau, các lực này cho một lực hướng lên $W$ và một mômen lực cân bằng với mômen lực của tải. Các mũi tên được vẽ theo tỉ lệ trong mỗi hình nhỏ.
:::

Một cái dầm ngàm vào tường cũng hoạt động theo cách đó, như @fig:cantilever (b) cho thấy. Tường đẩy lên ở gần mặt ngoài, và đẩy xuống ở đầu dầm nằm sâu bên trong. Cùng nhau, các lực này cho một lực hướng lên bằng tải và một mômen lực cân bằng với mômen lực của tải. Tải càng ở xa, mômen lực này càng lớn, và dầm càng ép mạnh lên tường.

## Cẳng tay

Hãy cầm một cái túi nặng, giữ [cẳng tay]{.idx} nằm ngang, rồi sờ vào mặt trước cánh tay trên: [cơ nhị đầu]{.idx} đang căng cứng. Cẳng tay của bạn là một đòn bẩy như hình (c) của @fig:lever-law, với khuỷu tay là điểm tựa. Cơ kéo cẳng tay lên tại một điểm cách khuỷu tay vài xentimét, còn vật trong bàn tay thì ở xa. Vì vậy cơ phải kéo mạnh hơn nhiều so với trọng lượng của vật.

::: example ex:biceps (Lực của cơ nhị đầu)
Bạn cầm một vật $\qty{5.0}{kg}$ trong tay, với cẳng tay nằm ngang và cánh tay trên thẳng đứng, như trên @fig:forearm. Lấy các giá trị điển hình của một người lớn. Cơ nhị đầu kéo thẳng lên tại điểm cách khớp khuỷu tay $\qty{4.0}{cm}$, và vật cách khuỷu tay $\qty{33}{cm}$. Cẳng tay và bàn tay có khối lượng $\qty{1.5}{kg}$, với trọng tâm cách khuỷu tay $\qty{17}{cm}$. Tìm lực của cơ nhị đầu và lực của cánh tay trên tác dụng lên cẳng tay tại khuỷu tay.

*Ước lượng.* Các cánh tay đòn có tỉ số $33/4{,}0 \approx 8$, nên cơ kéo với lực khoảng tám lần trọng lượng của vật, $8 \times \qty{49}{N} \approx \qty{400}{N}$, cộng thêm một chút cho cẳng tay.

*Lời giải.* Lấy mômen lực đối với khuỷu tay, nơi lực chưa biết của khớp tác dụng:
$$ F_m \times \qty{0.040}{m} = \qty{5.0}{kg} \times \const{g} \times \qty{0.33}{m} + \qty{1.5}{kg} \times \const{g} \times \qty{0.17}{m} = \qty{16.19}{N m} + \qty{2.50}{N m} , $$
nên $F_m = \qty{467}{N}$. Riêng vật đã cần $\qty{405}{N}$, gấp $8{,}25$ lần trọng lượng của nó; cẳng tay thêm $\qty{62}{N}$. Phương trình lực cho lực của khớp: $F_e = F_m - (\qty{5.0}{kg} + \qty{1.5}{kg}) \times \const{g} = \qty{403}{N}$. Lực này dương, nên với $F_e$ được vẽ hướng xuống trong giản đồ, cánh tay trên ép xuống cẳng tay tại khuỷu tay với lực $\qty{403}{N}$.

*Kiểm tra.* Các mômen lực đối với điểm đặt lực của cơ nhị đầu: $F_e \times \qty{0.040}{m} = \qty{16.1}{N m}$, còn vật và cẳng tay cho $\qty{49.05}{N} \times \qty{0.29}{m} + \qty{14.72}{N} \times \qty{0.13}{m} = \qty{16.1}{N m}$ theo chiều ngược lại.
:::

::: figure fig:forearm {fig=m1-10-forearm width=1}
(a) Xương cánh tay, cơ nhị đầu và một vật trong bàn tay, với cẳng tay nằm ngang. (b) Giản đồ lực của cẳng tay và bàn tay. Cơ kéo lên với lực $F_m$ tại điểm cách khuỷu tay $\qty{4.0}{cm}$, và lực của khớp $F_e$ tác dụng tại khuỷu tay. Trọng lượng của cẳng tay đặt tại $\qty{17}{cm}$, và trọng lượng của vật đặt tại $\qty{33}{cm}$. Các mũi tên được vẽ theo tỉ lệ; lực của cơ lớn hơn chín lần trọng lượng của vật.
:::

Cơ kéo ở gần khớp thì bất lợi khi giữ vật nặng, nhưng bù lại bàn tay đi được quãng đường gấp tám lần độ co của cơ, và nhanh gấp tám lần. Các loài vật chạy hay ném đều tận dụng sự đánh đổi này. Lực lớn tại khớp là một lí do khiến sụn của khuỷu tay và của đầu gối bị mòn theo tuổi tác.

## Khung gồm các tam giác

Hãy nhìn lên mái một nhà ga hay cần của một cần trục, bạn sẽ thấy những thanh thẳng ghép thành các tam giác. Khung gồm các thanh thẳng nối với nhau ở hai đầu như vậy gọi là [giàn]{.idx}. Trong một mô hình đơn giản, mỗi nút là một chốt không tạo ra mômen lực, và các tải chỉ tác dụng tại các nút. Khi đó mỗi thanh chỉ chịu lực ở hai đầu, và để thanh đứng yên, hai lực này phải bằng nhau, ngược chiều và nằm dọc theo thanh. Vậy mỗi thanh chịu kéo hoặc chịu nén dọc theo chiều dài của nó, và điều kiện cân bằng của mỗi nút, coi như một điểm, cho các lực trong các thanh.

::: example ex:roof-truss (Các lực trong giàn mái)
Hai thanh kèo của một mái nhà gặp nhau ở đỉnh, mỗi thanh hợp với phương ngang góc $30^\circ$, và một thanh giằng nằm ngang nối hai đầu dưới của chúng, như trên @fig:truss. Giàn đặt trên hai bức tường ở dưới hai góc dưới của nó. Một tải $\qty{2.0}{kN}$ tác dụng tại nút đỉnh. Bỏ qua trọng lượng của các thanh. Tìm lực trong mỗi thanh kèo và trong thanh giằng.

*Lời giải.* Do đối xứng, mỗi bức tường đẩy lên với lực $\qty{1.0}{kN}$. Tại nút đỉnh có ba lực tác dụng: tải hướng xuống, và lực đẩy của mỗi thanh kèo dọc theo thanh đó. Mỗi thanh kèo đẩy lên dọc theo chiều dài của nó với lực $F_C$, hợp với phương ngang góc $30^\circ$. Các phần nằm ngang triệt tiêu nhau, còn các phần thẳng đứng đỡ tải: $2F_C\sin 30^\circ - \qty{2.0}{kN} = 0$, nên $F_C = \qty{2.0}{kN}/(2\sin 30^\circ) = \qty{2.0}{kN}$, một lực nén. Tại một góc dưới, thanh kèo đẩy xuống và ra ngoài dọc theo chiều dài của nó với lực $F_C$, bức tường đẩy lên với lực $\qty{1.0}{kN}$, và thanh giằng kéo vào trong với lực căng $F_T$. Các lực nằm ngang cho $F_T = F_C\cos 30^\circ = \qty{2.0}{kN} \times \cos 30^\circ = \qty{1.73}{kN}$, và các lực thẳng đứng cho $F_C\sin 30^\circ = \qty{1.0}{kN}$, phù hợp với lực của bức tường.

*Kiểm tra.* Một mái thoải hơn cần các lực lớn hơn: với $\sin\theta$ ở mẫu số, $F_C = \qty{1.0}{kN}/\sin\theta$ tăng không giới hạn khi góc $\theta$ tiến tới không. Thanh giằng giữ cho chân các thanh kèo không choãi ra và không đẩy hai bức tường ra xa nhau.
:::

::: figure fig:truss {fig=m1-10-truss width=1}
(a) Một giàn mái gồm hai thanh kèo và một thanh giằng, với một tải ở đỉnh và các lực của tường tại các góc dưới. (b) Các lực tác dụng lên nút đỉnh: tải và các lực đẩy $F_C$ của hai thanh kèo, có tổng bằng không. (c) Các lực tác dụng lên góc dưới bên trái: lực đẩy $F_C$ của thanh kèo, lực của tường và lực kéo $F_T$ của thanh giằng. Mỗi tam giác khép kín gồm các mũi tên là tổng bằng không, vẽ theo tỉ lệ.
:::

## Cái bàn bốn chân

Bàn ba chân đứng vững trên mọi mặt sàn, và ba lực ở ba chân suy ra được từ ba phương trình: các lực thẳng đứng, và các mômen lực đối với hai trục nằm ngang. Bàn bốn chân thường bị cập kênh, và ngay cả khi nó đứng trên cả bốn chân, các phương trình cũng không xác định được bốn lực. Với một tải $W$ ở tâm một cái bàn vuông, các lực bằng nhau $W/4$ ở mỗi chân thỏa mãn ba phương trình. Các lực $W/2$ ở hai chân đối diện và không có lực nào ở hai chân kia cũng thỏa mãn, như @fig:four-leg-table cho thấy, và mọi tổ hợp của hai cách đó cũng vậy.

::: definition def:statically-indeterminate (Siêu tĩnh)
Một vật là **siêu tĩnh** khi các gối đỡ của nó cho nhiều lực chưa biết hơn số lực mà các phương trình cân bằng có thể xác định.
:::

Trong thực tế, các lực của một vật siêu tĩnh vẫn có giá trị xác định, nhờ điều mà mô hình vật rắn bỏ qua: những biến dạng nhỏ. Mỗi chân bàn là một lò xo rất cứng, và lực của nó bằng độ cứng nhân với lượng mà nó bị nén. Một chân ngắn hơn các chân khác một phần mười milimét thì chịu ít lực hơn, và mặt sàn không phẳng làm thay đổi phần tải của từng chân. Để tìm các lực, bạn thêm các phương trình của biến dạng, mà Tập M7, Cơ học môi trường liên tục và Lí thuyết đàn hồi, đưa ra. Các kĩ sư thường thích các kết cấu siêu tĩnh, vì nếu một gối đỡ hỏng, các gối đỡ khác vẫn có thể chịu tải.

::: figure fig:four-leg-table {fig=m1-10-four-leg-table width=1}
Một cái bàn vuông với một tải $W$ ở tâm, nhìn từ trên xuống, với lực của từng chân. (a) Mỗi chân chịu $W/4$. (b) Hai chân đối diện mỗi chân chịu $W/2$, còn hai chân kia không chịu gì. Cả hai bộ lực đều thỏa mãn cả ba phương trình cân bằng. Chỉ những thay đổi nhỏ về hình dạng của các chân bàn và mặt sàn mới quyết định giữa hai bộ lực đó.
:::

Mô hình coi chân bàn là lò xo chỉ đúng với những thay đổi nhỏ về hình dạng. @fig:stress-strain cho thấy một thanh thép phản ứng thế nào khi bạn kéo nó. Lực chia cho diện tích tiết diện của thanh là ứng suất, và độ thay đổi chiều dài chia cho chiều dài là biến dạng tỉ đối. Lúc đầu, ứng suất tăng tỉ lệ với biến dạng tỉ đối, như với một lò xo. Quá giới hạn chảy, thanh giãn ra mà không cần thêm nhiều lực và không trở lại chiều dài ban đầu. Các kĩ sư giữ ứng suất trong mỗi thanh của một kết cấu thấp hơn nhiều so với giới hạn chảy.

::: figure fig:stress-strain {fig=m1-10-stress-strain width=1}
Phác họa ứng suất theo biến dạng tỉ đối của một thanh thép mềm khi bị kéo, với các giá trị điển hình. Phần đầu là một đường thẳng có hệ số góc $\qty{200}{GPa}$, phần đàn hồi, nơi thanh trở lại chiều dài ban đầu. Tại giới hạn chảy, gần $\qty{250}{MPa}$, thanh bắt đầu chảy dẻo; sau đó nó hóa bền đến ứng suất lớn nhất, gần $\qty{400}{MPa}$, thắt lại và đứt. Phần đàn hồi dốc đến mức phải vẽ lại với thang giãn rộng trong hình nhỏ.
:::

::: check chk:levers-and-beams
1. Một cái bập bênh có trục quay ở giữa. Một em bé $\qty{20}{kg}$ ngồi cách trục quay $\qty{1.5}{m}$. Một em bé $\qty{30}{kg}$ phải ngồi ở đâu để bập bênh cân bằng?
2. Trong @ex:biceps, lực của cơ nhị đầu thay đổi thế nào nếu bạn giữ vật với cẳng tay chúc xuống dưới phương ngang $30^\circ$, trong khi cơ vẫn song song với cánh tay trên? Trả lời không dùng con số.
3. Trên @fig:beam-two-supports, lực của mỗi gối đỡ bằng bao nhiêu khi người đứng ngay tại gối đỡ bên phải?
4. Một cái kệ đặt trên ba giá đỡ. Với các tải thẳng đứng, kệ có tĩnh định không? Giải thích.
:::
