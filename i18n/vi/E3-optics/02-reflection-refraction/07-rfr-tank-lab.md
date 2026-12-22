---
title: "Thực hành: định luật Snell trong bể nước"
source: content/E3-optics/02-reflection-refraction/07-rfr-tank-lab.md
source_hash: "2c8eb849"
translator: agent
reviewed_by: ""
---

Bài thực hành này kiểm tra định luật Snell bằng bút laser và hộp nước. Bạn chiếu chùm tia vào nước dưới tám góc tới và đọc góc khúc xạ trên thước đo góc đặt sau hộp. Đường thẳng qua các giá trị sin cho chiết suất của nước. Bạn so sánh nó với chiết suất từ bộ dữ liệu `refractive-index`. Sau đó bạn chiếu chùm tia đi lên từ trong nước để tìm góc giới hạn, và cuối cùng giam chùm tia trong tia nước. @fig:rfr-lab-setup cho thấy cách bố trí. Các bảng và đồ thị của mục này cho thấy số đọc mô phỏng, không phải phép đo.

::: figure fig:rfr-lab-setup {fig=e3-02-lab-setup width=1}
(a) Cách bố trí nhìn từ phía trước. Thước đo góc in trên giấy được dán vào thành sau của hộp trong suốt, tâm thước nằm trên mặt nước. Chùm tia của bút laser đi xuống qua không khí dưới góc $\theta_1$. Nó sượt qua tờ giấy và gặp mặt nước tại tâm thước đo góc. Trong nước hơi đục như sữa, nó hiện thành vạch đỏ dưới góc $\theta_2$. Tấm bìa mờ hứng chùm tia do mặt nước phản xạ. (b) Để đo góc giới hạn, chùm tia đi vào qua thành bên và đi lên tới tâm từ trong nước. Hình vẽ không theo tỉ lệ.
:::

## Đường thẳng từ định luật Snell

Với ánh sáng đi từ không khí vào nước, định luật Snell có dạng $\sin\theta_1 = n\sin\theta_2$. Ở đây $n$ là chiết suất của nước so với không khí. Vậy
$$ \sin\theta_2 = \frac{1}{n}\,\sin\theta_1 . $$ {#eq:rfr-lab-line}
Đồ thị của $\sin\theta_2$ theo $\sin\theta_1$ là đường thẳng qua gốc tọa độ với hệ số góc $1/n$. Đồ thị của $\theta_2$ theo $\theta_1$ sẽ là đường cong, và khó kiểm tra hình dạng của nó bằng mắt. Đường thẳng cũng kiểm tra chính định luật. Nếu tỉ số các sin thay đổi theo góc, các điểm sẽ không nằm trên cùng một đường thẳng qua gốc.

::: lab lab:rfr-water-tank (Định luật Snell trong bể nước) {kind=home kit=optics}
*Mục tiêu.* Đo góc khúc xạ trong nước ở tám góc tới từ $10^\circ$ tới $80^\circ$. Tìm chiết suất của nước từ hệ số góc của $\sin\theta_2$ theo $\sin\theta_1$. Đo góc giới hạn từ trong nước và so sánh hai giá trị chiết suất. Dẫn chùm tia dọc theo tia nước.

*Dụng cụ.* Bút laser đỏ cấp 2, công suất dưới 1 mW và có nhãn ghi điều đó. Kẹp hoặc chồng sách để giữ bút. Hộp nhựa trong có thành phẳng, dài khoảng \qty{20}{cm} và cao khoảng \qty{15}{cm}, chẳng hạn hộp đựng thức ăn. Nước, vài giọt sữa, thước đo góc in trên giấy đường kính khoảng \qty{15}{cm}, băng dính và tấm bìa trắng mờ. Cho phần tia nước: chai nhựa trong và cây đinh để đục lỗ khoảng \qty{4}{mm} gần đáy chai.

*Các bước.*

1. Dán thước đo góc vào mặt ngoài thành sau của hộp. Đặt vạch không nằm ngang và tâm thước ở khoảng nửa chiều cao của hộp. Vẽ trên giấy đường thẳng đứng qua tâm: đây là pháp tuyến.
2. Đổ nước vào hộp tới đúng vạch không của thước đo góc. Nhỏ sữa từng giọt và khuấy, tới khi chùm tia hiện thành vạch đỏ mảnh trong nước. Quá nhiều sữa làm vạch bị nhòe.
3. Đặt hộp lên bàn, thấp hơn tầm mắt khi bạn ngồi. Giữ tấm bìa mờ phía trên hộp, ở phía bên kia pháp tuyến so với bút laser, để chùm phản xạ rơi lên đó.
4. Kẹp bút laser phía trên mặt nước, sát thành sau. Hướng nó vào tâm thước đo góc sao cho chùm tia sượt qua tờ giấy và vẽ lên đó vạch đỏ. Đặt vạch trong không khí ở $\theta_1 = 10^\circ$ so với pháp tuyến.
5. Nhìn thẳng qua thành trước, mắt ngang với điểm bạn đọc. Đọc góc $\theta_2$ của vạch trong nước so với pháp tuyến, chính xác tới $0{,}5^\circ$. Ảnh chụp thẳng góc, với điện thoại thấp hơn tầm mắt, sẽ giúp ích.
6. Làm tương tự với $\theta_1 = 20^\circ$, 30, 40, 50, 60, 70 và $80^\circ$.
7. Để đo góc giới hạn, chuyển bút laser sang cạnh hộp. Hướng nó đi lên qua thành bên vào tâm mặt nước (@fig:rfr-lab-setup b). Ở mọi bước, hứng chùm tia ló khỏi nước trên tấm bìa. Nghiêng bút từ từ, để chùm tia trong nước gặp mặt nước dưới góc ngày càng lớn so với pháp tuyến. Chùm ló cúi dần xuống phía mặt nước và mờ đi. Tại một góc, nó đi sát mặt nước rồi tắt, và chùm phản xạ vào nước trở nên sáng. Đọc góc $\theta_\mathrm{c}$ này trong nước trên thước đo góc.
8. Cho phần tia nước, đục lỗ trên chai, bịt lỗ bằng ngón tay rồi đổ đầy nước và một giọt sữa vào chai. Đặt chai ở mép bồn rửa và làm tối căn phòng. Hướng bút laser xuyên qua chai từ phía đối diện, nằm ngang, vào lỗ. Không ai được đứng trước lỗ. Bỏ ngón tay ra. Quan sát ánh sáng đi theo tia nước xuống bồn rửa.

::: safety
Chỉ dùng bút laser đỏ cấp 2, công suất dưới 1 mW và có nhãn ghi điều đó. Không bao giờ dùng bút laser xanh lục, xanh lam hay bút "công suất cao". Không bao giờ nhìn vào chùm tia. Không bao giờ nhìn vào ánh phản xạ của nó từ mặt nước, thành hộp, chai hay cốc thủy tinh. Mặt nước phản xạ một phần chùm tia lên trên. Vì vậy hãy giữ tấm bìa mờ phía trên hộp, và giữ đầu bạn ngoài mặt phẳng của chùm tia. Đọc góc từ phía trước, qua thành hộp, không bao giờ từ phía trên mặt nước. Không bao giờ chiếu chùm tia vào người, động vật, xe cộ, máy bay hay bầu trời. Chỉ chiếu nó vào tấm bìa, bức tường mờ hoặc bồn rửa, và giữ nó thấp hơn tầm mắt. Tắt bút mỗi khi bạn di chuyển nó. Trong phòng tối, trước hết hãy dọn sạch sàn và để sẵn ngọn đèn trong tầm tay. Lau ngay nước bị đổ, và giữ nước tránh xa ổ điện và máy tính xách tay.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong các bảng của mục này là số đọc mô phỏng, không phải phép đo. Chúng được tính từ định luật Snell với $n = 1{,}3313$, với sai số ngẫu nhiên $0{,}3^\circ$ ở mỗi góc khúc xạ, rồi làm tròn tới $0{,}5^\circ$. Hãy tự làm các lượt đo và dùng số liệu của chính bạn.

Bảng cho các góc khúc xạ ở tám góc tới, sin của chúng, và tỉ số $\sin\theta_1/\sin\theta_2$ ở mỗi hàng.

| $\theta_1$ (°) | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\theta_2$ (°) | 7,5 | 15,0 | 22,0 | 29,0 | 35,0 | 40,5 | 44,5 | 48,0 |
| $\sin\theta_1$ | 0,1736 | 0,3420 | 0,5000 | 0,6428 | 0,7660 | 0,8660 | 0,9397 | 0,9848 |
| $\sin\theta_2$ | 0,1305 | 0,2588 | 0,3746 | 0,4848 | 0,5736 | 0,6494 | 0,7009 | 0,7431 |
| tỉ số | 1,330 | 1,321 | 1,335 | 1,326 | 1,336 | 1,333 | 1,341 | 1,325 |

Các tỉ số phân tán trong khoảng từ 1,321 tới 1,341. Các hàng ở góc nhỏ cho tỉ số kém chính xác nhất. Ở $\theta_1 = 10^\circ$, sai số $0{,}5^\circ$ của $\theta_2$ làm tỉ số thay đổi khoảng 0,08, còn ở $80^\circ$ chỉ 0,010. Vì vậy trung bình cộng đơn thuần của các tỉ số không phải giá trị tốt nhất. Đường thẳng qua gốc tọa độ gán trọng số cho các hàng hợp lí hơn. Hệ số góc của nó bằng tổng các tích $\sin\theta_1\sin\theta_2$ trên mọi hàng, chia cho tổng các $\sin^2\theta_1$. Với các số đọc này, hệ số góc là $0{,}7506$. Sai số chuẩn của nó, tính từ độ phân tán của các điểm quanh đường thẳng, là $0{,}0013$. Vậy
$$ n = \frac{1}{0.7506} = 1.3323 \pm 0.0023 . $$
@fig:rfr-lab-record cho thấy các điểm và đường thẳng.

::: figure fig:rfr-lab-record {fig=e3-02-lab-record width=1}
Số đọc mô phỏng của bài thực hành, không phải phép đo. (a) $\sin\theta_2$ theo $\sin\theta_1$ ở tám góc, với đường thẳng qua gốc tọa độ khớp nhất. Hệ số góc của nó là $1/n$. (b) Các phần dư, tức khoảng cách từ mỗi điểm tới đường thẳng, theo $\sin\theta_1$. Chúng phân tán quanh giá trị không, không có xu hướng nào.
:::

Bút laser đỏ có bước sóng khoảng \qty{650}{nm}. Ở bước sóng này và ở \qty{20}{°C}, bộ dữ liệu `refractive-index` cho chiết suất của nước là 1,3317 so với chân không. So với không khí, nó là 1,3313. Giá trị khớp được phù hợp với nó trong phạm vi nửa sai số chuẩn. Các phần dư ở @fig:rfr-lab-record không cho thấy đường cong nào. Vậy định luật Snell đúng từ $10^\circ$ tới $80^\circ$ trong phạm vi sai số đọc.

Góc giới hạn cho giá trị thứ hai. Số đọc $\theta_\mathrm{c} = 48{,}5^\circ$ với sai số $0{,}5^\circ$ cho, theo @eq:rfr-critical, $n = 1/\sin 48{,}5^\circ = 1{,}335$, với sai số 0,010. Giá trị này phù hợp với phép khớp, nhưng kém chính xác hơn bốn lần. Hệ số góc dự đoán $\theta_\mathrm{c} = \arcsin 0{,}7506 = 48{,}6^\circ$.

## Độ bất định

Phép khớp cho $n$ chính xác tới 0,2 phần trăm, nhưng ba sai số hệ thống có thể lớn hơn. Thứ nhất, tâm thước đo góc có thể không nằm trên mặt nước. Khi đó chùm tia gặp mặt nước lệch khỏi tâm, và cả hai góc đều được đọc từ sai điểm. Độ lệch \qty{1}{mm} ở bán kính \qty{7}{cm} làm số đọc thay đổi tới $0{,}8^\circ$. Hãy kiểm tra rằng chùm tia trong không khí và trong nước đều đi qua tâm. Thứ hai, thành trước khúc xạ ánh sáng trên đường tới mắt bạn. Nhìn xiên, vạch trong nước có vẻ bị dịch đi, như ống hút ở @fig:rfr-straw. Hãy đọc thẳng góc. Cuối cùng, nước làm ướt thành hộp và dâng cong lên ở đó. Vì vậy mặt nước sát tờ giấy không phẳng. Hãy đọc vạch không ở giữa hộp, xa thành.

Ở độ chính xác này, nhiệt độ không đáng kể. Chiết suất của nước giảm khoảng $1 \times 10^{-4}$ mỗi độ [@daimon2007]. Vì vậy nước máy ở \qty{15}{°C} chỉ khác nước ở \qty{20}{°C} ở chữ số thập phân thứ tư.

::: check chk:rfr-tank-lab
1. Vì sao bài thực hành vẽ $\sin\theta_2$ theo $\sin\theta_1$, mà không vẽ $\theta_2$ theo $\theta_1$?
2. Vì sao hàng ở $\theta_1 = 10^\circ$ cho giá trị $n$ kém chính xác nhất?
3. Dùng chiết suất khớp được để dự đoán $\theta_2$ ở $\theta_1 = 45^\circ$.
:::
