---
title: Cầu vồng
source: content/B1-physics-of-everyday-things/10-colour-and-light/04-col-rainbow.md
source_hash: "2d4ede7d"
translator: agent
reviewed_by: ""
---

Một buổi sáng nắng, một giọt sương treo trên đầu một chiếc lá. Nghiêng đầu một chút, giọt sương lóe đỏ, rồi vàng, rồi lục và lam. Mỗi màu rời giọt theo một hướng riêng, và mắt bạn bắt được từng màu một. Một cơn mưa rào chứa hàng triệu giọt như thế. Làm sao chúng tạo ra một cung duy nhất ở một góc duy nhất, giống nhau với mọi người?

## Một tia sáng trong giọt nước

Giọt mưa nhỏ có dạng cầu, được sức căng mặt ngoài giữ hình (@sec:srf-pressure-in-drops). Lấy một giọt và chiếu một tia nắng vào nó. @fig:col-drop-ray dõi theo tia đó. Tia đi vào ở mặt trước và bị bẻ về phía pháp tuyến, theo định luật khúc xạ. Nó đi qua giọt và gặp mặt sau. Ở đó phần lớn ánh sáng đi ra ngoài, nhưng một phần nhỏ bị phản xạ. Phần này đi qua giọt lần nữa, gặp mặt trước và đi ra, bị bẻ ra xa pháp tuyến.

Chỗ tia chạm vào giọt quyết định toàn bộ đường đi của nó. Gọi $b$ là khoảng cách từ tia tới đường thẳng qua tâm, tính theo phần của bán kính. Tia có $b = 0$ đập thẳng vào giọt, còn tia có $b = 1$ lướt qua mép giọt. Bán kính tại điểm tới là pháp tuyến, nên tia gặp nó ở góc $\theta_\mathrm{i}$ với $\sin\theta_\mathrm{i} = b$. Bên trong, tia đi tiếp ở góc $\theta_\mathrm{r}$, với $\sin\theta_\mathrm{i} = n\sin\theta_\mathrm{r}$ theo @eq:rfr-snell.

Đường đi bên trong có một tính chất gọn gàng. Hai bán kính tới hai đầu mỗi dây cung tạo thành một tam giác có hai cạnh bằng nhau. Vì vậy tia gặp mặt sau của giọt ở góc $\theta_\mathrm{r}$ một lần nữa, và gặp mặt trước ở góc $\theta_\mathrm{r}$ thêm lần nữa. Nó đi ra ở góc $\theta_\mathrm{i}$, đúng góc mà nó đã đi vào.

Giờ hãy đếm xem tia quay bao nhiêu. Ở chỗ vào, nó quay một góc $\theta_\mathrm{i} - \theta_\mathrm{r}$. Ở mặt sau, nó quay $180^\circ - 2\theta_\mathrm{r}$, như ở bất kì tấm gương nào. Ở chỗ ra, nó lại quay $\theta_\mathrm{i} - \theta_\mathrm{r}$. Cả ba lần quay đều cùng một chiều, nên tổng góc lệch $D$ là
$$ D = 180^\circ + 2\theta_\mathrm{i} - 4\theta_\mathrm{r} . $$ {#eq:col-deviation}
Một tia quay thẳng trở lại sẽ có $D = 180^\circ$. Vì vậy $180^\circ - D$ là góc giữa tia đi ra và hướng ngược về phía Mặt Trời.

::: figure fig:col-drop-ray {fig=b1-10-drop-ray width=0.85 interactive=col-drop-rays}
Một tia nắng trong một giọt nước hình cầu, đi vào ở độ cao $b = 0{,}86$ bán kính phía trên tâm. Tia gặp giọt ở góc $\theta_\mathrm{i}$ so với pháp tuyến và đi tiếp ở góc $\theta_\mathrm{r}$. Nó bị phản xạ một lần ở mặt sau và đi ra ở mặt trước, lại ở góc $\theta_\mathrm{i}$. Tổng cộng nó đã quay một góc $D$, và đi ra ở góc $180^\circ - D$ so với hướng ngược về phía Mặt Trời. Trong hình động, người đọc dời điểm vào và đặt bước sóng. Một đồ thị bên cạnh giọt vẽ $180^\circ - D$ theo $b$, có đánh dấu tia đang xét.
:::

::: example ex:col-drop-half (Một tia ở nửa đường ra mép)
Một tia nắng đi vào giọt ở $b = 0{,}5$. Nó quay bao nhiêu, nếu bị phản xạ một lần bên trong? Lấy $n = 1{,}333$.

*Ước lượng.* Một tia đập thẳng vào giọt sẽ quay thẳng trở lại, với $D = 180^\circ$. Một tia ở nửa đường ra mép hẳn quay ít hơn một chút và trở lại ở một góc nhỏ.

*Lời giải.* Tia gặp giọt ở góc $\theta_\mathrm{i} = 30^\circ$, vì $\sin 30^\circ = 0{,}5$. Bên trong,
$$ \sin\theta_\mathrm{r} = \frac{0.5}{1.333} = 0.3751 , \qquad \theta_\mathrm{r} = 22.03^\circ . $$
Theo @eq:col-deviation,
$$ D = 180^\circ + 2 \times 30^\circ - 4 \times 22.03^\circ = 151.9^\circ . $$
Tia đi ra ở góc $180^\circ - 151{,}9^\circ = 28{,}1^\circ$ so với hướng ngược về phía Mặt Trời.

*Kiểm tra.* Kết quả nhỏ hơn $180^\circ$, đúng như ước lượng. Cả ba góc đều tính bằng độ, nên tổng cũng tính bằng độ.
:::

## Nơi các tia dồn lại

Ánh nắng rọi lên cả mặt giọt, với mọi $b$ từ 0 tới 1. Mỗi tia đi ra ở góc riêng của nó. @fig:col-deviation vẽ góc đó, $180^\circ - D$, theo $b$. Gần tâm, góc tăng theo $b$, như tia của @ex:col-drop-half đã cho thấy. Nó tăng ngày càng chậm, dừng lại gần $b = 0{,}86$ rồi giảm trở lại. Không tia nào phản xạ một lần trở lại ở góc lớn hơn khoảng $\qty{42}{°}$.

::: figure fig:col-deviation {fig=b1-10-deviation width=1}
Góc giữa một tia rời giọt và hướng ngược về phía Mặt Trời, theo điểm vào $b$. Các đường phía dưới là của tia phản xạ một lần bên trong, các đường phía trên là của tia phản xạ hai lần. Đường liền nét là ánh sáng đỏ ở $\qty{700}{nm}$ và đường đứt nét là ánh sáng tím ở $\qty{400}{nm}$. Tia phản xạ một lần đạt nhiều nhất $\qty{42.4}{°}$ với màu đỏ và $\qty{40.6}{°}$ với màu tím. Tia phản xạ hai lần đạt không dưới $\qty{50.2}{°}$ với màu đỏ và $\qty{53.6}{°}$ với màu tím. Không tia nào thuộc cả hai loại đi ra giữa $\qty{42.4}{°}$ và $\qty{50.2}{°}$, dải tô bóng.
:::

Đỉnh đường cong bằng phẳng, và chính điều đó tạo nên cung cầu vồng. Gần đỉnh, một khoảng rộng của $b$ cho gần như cùng một góc. Tất cả các tia đó rời giọt cùng nhau, thành một chùm sáng. Các tia xa đỉnh trải ra trên nhiều góc và chỉ cho một vầng sáng mờ. @fig:col-drop-fan vẽ hai mươi tia cách đều nhau trên giọt. Các tia gần $b = 0{,}86$ đi ra gần như song song, còn các tia khác xòe ra.

::: figure fig:col-drop-fan {fig=b1-10-drop-fan width=0.85}
Hai mươi tia nắng song song, cách đều nhau trên nửa trên của một giọt, mỗi tia được dõi theo qua một lần phản xạ bên trong rồi ra ngoài. Bốn tia đi vào giữa $b = 0{,}78$ và $b = 0{,}93$ đi ra gần như song song, giữa $\qty{40.4}{°}$ và $\qty{42.0}{°}$ so với hướng ngược về phía Mặt Trời. Chúng được vẽ đậm hơn. Các tia đi vào gần tâm hơn hoặc gần mép hơn thì đi ra trải trên nhiều góc. Bên ngoài giọt chỉ vẽ đường đi sau lần phản xạ.
:::

Đỉnh đường cong là chỗ $D$ nhỏ nhất, nên độ dốc ở đó bằng không. Theo @eq:col-deviation, độ dốc là $\mathrm{d}D/\mathrm{d}\theta_\mathrm{i} = 2 - 4\,\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i}$. Nó bằng không khi $\theta_\mathrm{r}$ thay đổi chậm bằng một nửa $\theta_\mathrm{i}$. Định luật khúc xạ, xét từng bước nhỏ một, cho $\cos\theta_\mathrm{i} = n\cos\theta_\mathrm{r}\,\mathrm{d}\theta_\mathrm{r}/\mathrm{d}\theta_\mathrm{i}$. Tại góc lệch nhỏ nhất, hệ thức này thành $2\cos\theta_\mathrm{i} = n\cos\theta_\mathrm{r}$. Bình phương hai vế và thay $n^2\cos^2\theta_\mathrm{r} = n^2 - \sin^2\theta_\mathrm{i}$, cũng từ định luật khúc xạ. Khi đó $4\cos^2\theta_\mathrm{i} = n^2 - 1 + \cos^2\theta_\mathrm{i}$, nên
$$ \cos^2\theta_\mathrm{i} = \frac{n^2 - 1}{3} . $$ {#eq:col-rainbow-min}
Tia có góc lệch nhỏ nhất này là tia cầu vồng. Góc nó hợp với hướng ngược về phía Mặt Trời là **góc cầu vồng**.

::: example ex:col-rainbow-angle (Góc của cung cầu vồng)
Hãy tìm góc cầu vồng của nước với $n = 1{,}333$.

*Ước lượng.* Đường cong của @fig:col-deviation đạt đỉnh hơi trên $40^\circ$, gần $b = 0{,}86$.

*Lời giải.* Theo @eq:col-rainbow-min,
$$ \cos^2\theta_\mathrm{i} = \frac{1.333^2 - 1}{3} = \frac{0.7769}{3} = 0.2590 , \qquad \cos\theta_\mathrm{i} = 0.5089 , \qquad \theta_\mathrm{i} = 59.41^\circ . $$
Vậy $b = \sin 59{,}41^\circ = 0{,}8608$. Bên trong, $\sin\theta_\mathrm{r} = 0{,}8608/1{,}333 = 0{,}6458$, nên $\theta_\mathrm{r} = 40{,}23^\circ$. Theo @eq:col-deviation,
$$ D = 180^\circ + 2 \times 59.41^\circ - 4 \times 40.23^\circ = 137.9^\circ . $$
Góc cầu vồng là $180^\circ - 137{,}9^\circ = 42{,}1^\circ$.

*Kiểm tra.* Giá trị của $b$ khớp với đỉnh đường cong. Góc chỉ phụ thuộc vào $n$, không phụ thuộc vào kích thước giọt. Vì vậy giọt cỡ nào cũng gửi chùm sáng của nó theo cùng một hướng.
:::

## Thứ tự các màu

Chiết suất của nước hơi khác nhau với mỗi màu (@fig:col-index), nên mỗi màu có góc cầu vồng riêng. Với ánh sáng đỏ ở $\qty{700}{nm}$, $n = 1{,}3305$. @eq:col-rainbow-min cho $\theta_\mathrm{i} = 59{,}56^\circ$ và $\theta_\mathrm{r} = 40{,}39^\circ$, nên $D = 137{,}56^\circ$ và góc cầu vồng là $\qty{42.4}{°}$. Với ánh sáng tím ở $\qty{400}{nm}$, $n = 1{,}3436$. Khi đó $\theta_\mathrm{i} = 58{,}80^\circ$ và $\theta_\mathrm{r} = 39{,}54^\circ$, nên $D = 139{,}44^\circ$ và góc là $\qty{40.6}{°}$. Màu đỏ rời giọt ở góc lớn hơn, nên màu đỏ nằm ở mép ngoài của cung và màu tím ở mép trong.

Cung cầu vồng rộng $\qty{1.9}{°}$ từ đỏ tới tím, gần gấp bốn bề rộng của Mặt Trăng tròn. Bản thân Mặt Trời rộng $\qty{0.5}{°}$, và mỗi điểm trên mặt nó tạo ra một cung riêng. Điều đó làm mỗi màu nhòe ra trên nửa độ. Vì vậy các màu của một cầu vồng thật chồng lên nhau, và màu tím thường lẫn vào màu lam.

Những giọt nào gửi ánh sáng tới mắt bạn? Một giọt gửi chùm đỏ của nó ở góc $\qty{42.4}{°}$ so với đường thẳng ngược về phía Mặt Trời. Đường thẳng đó đi qua đầu bạn và kết thúc ở [điểm đối Mặt Trời]{.idx}, nơi bóng đầu bạn rơi xuống. Đó là điểm trên bầu trời nằm đối diện thẳng với Mặt Trời. Vì vậy mọi giọt nằm cách điểm đối Mặt Trời $\qty{42.4}{°}$, nhìn từ mắt bạn, đều gửi tới bạn ánh sáng đỏ. Các giọt đó nằm trên một hình nón có đỉnh ở mắt bạn, như @fig:col-cone cho thấy. Một giọt gần trục hình nón hơn một chút gửi tới bạn ánh sáng tím. Hình nón ánh sáng này, nhìn từ bên trong, chính là **cầu vồng**.

::: figure fig:col-cone {fig=b1-10-cone width=1 interactive=col-rainbow-sky}
Một người quan sát quay lưng về phía Mặt Trời, khi Mặt Trời ở $\qty{20}{°}$ trên đường chân trời. Đường thẳng từ Mặt Trời qua mắt đi tiếp tới điểm đối Mặt Trời, ở $\qty{20}{°}$ dưới đường chân trời. Các giọt nằm trên một hình nón có nửa góc ở đỉnh $\qty{42}{°}$ quanh đường thẳng này gửi tia cầu vồng tới mắt. Đỉnh cung đứng ở $\qty{22}{°}$ trên đường chân trời. Mặt đất che khuất phần hình nón dưới đường chân trời. Trong hình động, người đọc đặt độ cao của Mặt Trời, và các cung cầu vồng nhô lên rồi chìm xuống.
:::

Hình nón dẫn tới vài hệ quả dễ thấy. Cung cầu vồng là một phần của đường tròn quanh điểm đối Mặt Trời. Mỗi người đứng ở đỉnh hình nón của riêng mình, nên hai người thấy hai cầu vồng khác nhau, do những giọt khác nhau tạo ra. Bạn không thể đi tới chân cầu vồng, vì hình nón di chuyển theo bạn. Mặt Trời càng cao thì điểm đối Mặt Trời càng thấp và cung càng thấp. Từ mặt đất bằng phẳng, bạn thấy nhiều nhất là nửa đường tròn, lúc Mặt Trời mọc hoặc lặn. Từ máy bay, khi có cả giọt nước bên dưới, bạn có thể thấy trọn vòng tròn.

::: example ex:col-sun-height (Quá cao để có cầu vồng)
Mặt Trời cao nhất bao nhiêu thì bạn còn thấy được cầu vồng từ mặt đất bằng phẳng? Ở Hà Nội, tại vĩ độ $\qty{21.0}{°}$, có lúc nào bạn thấy cầu vồng vào buổi trưa không?

*Ước lượng.* Cung cầu vồng là một đường tròn khoảng $\qty{42}{°}$ quanh một điểm nằm dưới đường chân trời đúng bằng độ cao của Mặt Trời trên đó. Vì vậy cung phải biến mất khi Mặt Trời lên cao khoảng $\qty{42}{°}$.

*Lời giải.* Khi Mặt Trời ở độ cao $h$, điểm đối Mặt Trời nằm $h$ dưới đường chân trời. Đỉnh của mép đỏ đứng ở $\qty{42.4}{°} - h$ trên đường chân trời. Nó chìm xuống dưới mặt đất khi $h$ vượt quá $\qty{42.4}{°}$. Vào buổi trưa, Mặt Trời ở Hà Nội thấp nhất vào ngày đông chí, ở $90^\circ - 21{,}0^\circ - 23{,}4^\circ = 45{,}6^\circ$, trong đó $23{,}4^\circ$ là độ nghiêng của trục Trái Đất. Góc này lớn hơn $\qty{42.4}{°}$, nên cầu vồng chính không bao giờ đứng được trên mặt đất bằng phẳng vào buổi trưa.

*Kiểm tra.* Lúc Mặt Trời lặn, với $h = 0$, công thức cho một nửa đường tròn có đỉnh ở $\qty{42.4}{°}$, đúng như ta thấy. Cầu vồng ở vùng nhiệt đới thuộc về buổi sáng và buổi chiều muộn.
:::

## Cầu vồng thứ hai và dải tối

Một phần ánh sáng bị phản xạ hai lần bên trong giọt trước khi đi ra. @fig:col-second-bow dõi theo một tia như thế. Mỗi lần phản xạ ở mặt sau làm nó quay $180^\circ - 2\theta_\mathrm{r}$, nên với hai lần phản xạ, góc lệch là
$$ D = 360^\circ + 2\theta_\mathrm{i} - 6\theta_\mathrm{r} . $$
Tia này quay hơn $180^\circ$. Nó đi ra ở phía bên kia của đường thẳng ngược về phía Mặt Trời, ở góc $D - 180^\circ$. Các bước giống như với @eq:col-rainbow-min, giờ với $\theta_\mathrm{r}$ thay đổi chậm bằng một phần ba $\theta_\mathrm{i}$, cho $\cos^2\theta_\mathrm{i} = (n^2 - 1)/8$. Với số lần phản xạ $k$ bất kì,
$$ \cos^2\theta_\mathrm{i} = \frac{n^2 - 1}{k^2 + 2k} . $$ {#eq:col-bow-k}

::: figure fig:col-second-bow {fig=b1-10-second-bow width=0.85}
Một tia nắng đi vào giọt gần mép dưới và bị phản xạ hai lần bên trong trước khi đi ra. Nó quay hơn $180^\circ$. Nó đi ra từ phần trên của giọt và cắt đường của ánh sáng tới. Nó đi xuống ở góc khoảng $\qty{51}{°}$ so với hướng ngược về phía Mặt Trời. Hãy so sánh với tia của @fig:col-drop-ray, đi vào phía trên tâm và đi ra ở phía dưới.
:::

Với $n = 1{,}333$ và $k = 2$, công thức này cho $\theta_\mathrm{i} = 71{,}84^\circ$ và $\theta_\mathrm{r} = 45{,}47^\circ$. Khi đó $D = 230{,}9^\circ$, và cầu vồng thứ hai nằm cách điểm đối Mặt Trời $\qty{50.9}{°}$. Ở đây góc lệch có giá trị nhỏ nhất, nên góc $D - 180^\circ$ cũng có giá trị nhỏ nhất. Tia phản xạ hai lần tới được mọi góc lớn hơn nó và không tới góc nào nhỏ hơn. Với màu đỏ, $\theta_\mathrm{i} = 71{,}92^\circ$ và $\theta_\mathrm{r} = 45{,}60^\circ$ cho $\qty{50.2}{°}$. Với màu tím, $\theta_\mathrm{i} = 71{,}50^\circ$ và $\theta_\mathrm{r} = 44{,}90^\circ$ cho $\qty{53.6}{°}$. Vì vậy các màu của cầu vồng thứ hai xếp theo chiều ngược lại, với màu đỏ ở mép trong. Lần phản xạ thêm để nhiều ánh sáng thoát ra hơn, và cung mờ hơn.

Hãy nhìn lại @fig:col-deviation. Tia phản xạ một lần không bao giờ đi ra ở góc lớn hơn $\qty{42.4}{°}$, và tia phản xạ hai lần không bao giờ ở góc nhỏ hơn $\qty{50.2}{°}$. Bầu trời giữa hai cung không nhận ánh sáng từ loại tia nào, chỉ có ánh sáng yếu do không khí và các giọt tán xạ theo những cách khác. Vì vậy dải giữa hai cung tối hơn bầu trời bên trong cầu vồng thứ nhất, nơi các tia phản xạ một lần cũng rơi tới. Nó được gọi là **dải tối Alexander**, theo tên Alexander xứ Aphrodisias, người đã mô tả nó vào khoảng năm 200 [@boyer1959].

Cung thứ ba, với ba lần phản xạ, nằm cách chính Mặt Trời khoảng $\qty{42}{°}$, giữa vùng trời chói sáng về phía Mặt Trời. Nó mờ và khó thấy. @exr:col-third-bow tìm góc của nó.

## Đôi lời về sóng

Nhìn kĩ một cầu vồng sáng, bên trong mép tím của nó bạn có thể thấy những dải hồng và lục mờ. Đó là các cung giao thoa của cầu vồng. Mô hình tia sáng không giải thích được chúng. Gần tia cầu vồng, hai tia có $b$ khác nhau rời giọt theo cùng một hướng sau những quãng đường dài ngắn khác nhau. Sóng của chúng cộng vào hoặc triệt tiêu nhau, như hai âm gần nhau tạo ra phách (@sec:mus-scales). Thomas Young đã thấy điều này vào năm 1803. Các dải rộng nhất với những giọt nhỏ cùng một cỡ [@nussenzveig1977]. Lí thuyết sóng đầy đủ của cầu vồng, với hàm Airy, thuộc về Tập F10. Trong phần còn lại của cuốn sách này, mô hình tia sáng là đủ.

::: check chk:col-rainbow
1. Một tia đi vào giọt ở $b = 1$, lướt qua mép giọt. Theo @eq:col-deviation, sau một lần phản xạ nó đi ra ở góc bao nhiêu so với hướng ngược về phía Mặt Trời?
2. Mặt Trời ở $\qty{30}{°}$ trên đường chân trời. Đỉnh của cầu vồng chính cao bao nhiêu trên đường chân trời?
3. Cầu vồng thứ hai có màu đỏ ở mép trong hay mép ngoài? Vì sao nó mờ hơn cầu vồng thứ nhất?
:::
