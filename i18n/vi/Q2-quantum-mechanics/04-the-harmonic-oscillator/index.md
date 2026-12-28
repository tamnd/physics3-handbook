---
title: Dao động tử điều hoà
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/index.md
source_hash: "542d131d"
translator: agent
reviewed_by: ""
---

::: figure fig:qho-opening {fig=q2-04-opening width=1}
Phần ánh sáng mà khí cacbon monoxit ở nhiệt độ phòng lấy đi từ một chùm hồng ngoại. Dải này được tính từ các hằng số đo được của phân tử, ở $\qty{300}{K}$ [@huber1979]. Mũi tên chỉ bậc năng lượng của dao động. Nhiều vạch mảnh là do phân tử còn quay, và chuyển động quay thay đổi trong cùng khoảnh khắc ấy.
:::

Một phân tử cacbon monoxit gồm một nguyên tử cacbon và một nguyên tử oxi, gắn với nhau như hai quả bóng ở hai đầu một chiếc lò xo. Hãy chiếu ánh sáng hồng ngoại qua khí này. Phần lớn ánh sáng đi qua như thể ở đó chẳng có gì. Chỉ ở gần số sóng $\qty{2143}{cm^{-1}}$ là có một phần bị mất, @fig:qho-opening.

Mỗi photon của phần ánh sáng này mang $\qty{0.27}{eV}$. Hai nguyên tử nhận lấy nó và dao động mạnh hơn. Một quả bóng trên lò xo nhận được mọi năng lượng, đẩy nhẹ cũng được mà đẩy mạnh cũng được. Phân tử thì bước lên một bậc $\qty{0.27}{eV}$, và bậc tiếp theo cũng cao gần bằng thế. Để dao động mạnh hơn, nó không nhận phần năng lượng nào nhỏ hơn thế.

Còn một câu đố thứ hai. Hãy làm lạnh khí này đến mức nào tuỳ bạn. Quả bóng trên lò xo rồi cũng nằm yên. Hai nguyên tử thì không bao giờ, kể cả ở độ không tuyệt đối. Làm sao ta biết điều đó, và cái gì khiến chúng cứ động mãi?

Ở Chương 2, một chương trình máy tính đã tìm các mức của lò xo, và chúng cách đều nhau. Không ai bảo nó phải làm như vậy. Trong chương này ta tìm ra lí do. Câu trả lời đi xa hơn một phân tử rất nhiều, vì hầu như mọi thứ có thể đung đưa một chút đều là lò xo.

Mục 1 giải thích khẳng định ấy và tìm chiếc lò xo của cacbon monoxit (@sec:qho-everywhere). Mục 2 viết phương trình Schrödinger không còn một đơn vị nào. Khi đó trạng thái thấp nhất hiện ra chỉ sau hai dòng (@sec:qho-equation). Mục 3 tìm mọi mức còn lại bằng một chuỗi luỹ thừa bắt buộc phải kết thúc (@sec:qho-series). Mục 4 xem xét từng trạng thái và so chúng với một quả bóng trên lò xo (@sec:qho-states).

Rồi ta nhìn cũng chiếc lò xo ấy từ một phía khác. Mục 5 tìm ra các mức lần thứ hai, bằng hai toán tử đưa ta lên xuống một chiếc thang (@sec:qho-ladder). Mục 6 lấy từ chiếc thang các giá trị kì vọng, và quy tắc cho biết phân tử nhận được ánh sáng nào (@sec:qho-means). Mục 7 tạo ra một sóng dao động như một quả bóng (@sec:qho-coherent). Mục 8 trở về với phân tử thật. Ở đó các bậc thấp dần, và chiếc thang có chỗ hết (@sec:qho-molecules). Trong phần thực hành, bạn tìm lò xo của cacbon monoxit từ các mức của nó, và dựng một phân tử bằng hai chai nước (@sec:qho-molecule-lab).

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm tần số của dao động nhỏ quanh cực tiểu của một thế năng bất kì;
- nói được độ dài nào và năng lượng nào gắn với một lò xo, trước khi giải bất cứ thứ gì;
- giải thích vì sao không vật nào trên lò xo có thể nằm yên, và những phép đo nào cho thấy điều đó;
- giải bài toán dao động tử bằng chuỗi luỹ thừa, và nói được vì sao chỉ một số năng lượng cho ta một trạng thái;
- phác hoạ các trạng thái đầu tiên, và so một trạng thái cao với một quả bóng trên lò xo;
- lên xuống các mức bằng hai toán tử bậc thang, và lấy từ chúng các giá trị kì vọng mà không cần tích phân;
- nói được trạng thái kết hợp là gì, và vì sao một vật một gam trên lò xo vẫn dao động dù nó là sóng;
- từ những bậc thấp nhất, tìm tần số, độ phi điều hoà và độ sâu cái giếng của một phân tử;
- đoán trước dải của một đồng vị nặng hơn.

## Kiến thức cần có

Từ Chương 2, bạn cần các trạng thái dừng (@sec:sst-one-energy), các quy tắc về hình dạng (@sec:sst-shape) và các đuôi của giếng hữu hạn (@sec:sst-finite-well). Nửa sau của chương dùng toán tử động lượng (@eq:wfn-p-operator) và tổng của các trạng thái (@eq:sst-sum). Từ M1, bạn cần dao động nhỏ quanh một cực tiểu (@eq:small-oscillation) và khối lượng rút gọn (@def:reduced-mass), còn từ M2 là vật nặng gắn vào lò xo (@eq:sho). Về toán, bạn cần chuỗi Taylor (math3:N1) và một chút kiên nhẫn với chuỗi luỹ thừa mà ta sẽ dựng lên từng bước.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Bạn gắn một hạt lượng tử vào lò xo. Nó có thể có năng lượng bất kì không?
2. Trong khí cacbon monoxit, bạn thay mọi nguyên tử cacbon bằng cacbon 13 nặng hơn. Lò xo giữa hai nguyên tử vẫn như cũ. Các bậc năng lượng cao lên, thấp đi hay giữ nguyên?
3. Trong hộp, năng lượng càng lớn thì các mức càng xa nhau. Trên lò xo thì sao: các mức xa nhau dần, gần nhau dần, hay giữ nguyên khoảng cách?
4. Nếu khí đủ lạnh, hai nguyên tử của một phân tử có thể nằm yên không?
5. Một quả bóng trên lò xo thường được tìm thấy nhất ở gần hai đầu của dao động. Hạt lượng tử ở trạng thái thấp nhất thường được tìm thấy nhất ở đâu?
6. Một quả bóng có năng lượng cho trước không bao giờ ra xa hơn một điểm nhất định. Có khi nào bạn tìm thấy hạt lượng tử có cùng năng lượng ở phía ngoài điểm ấy không?
7. Một vật một gam trên lò xo dao động qua lại. Có sóng nào cũng làm như vậy mà vẫn giữ nguyên hình dạng không?
8. Bạn biết hai bậc thấp nhất của một phân tử. Bạn có nói được cần bao nhiêu năng lượng để phá vỡ nó không?
