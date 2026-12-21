---
title: Đường sức điện
source: content/E1-electricity-and-magnetism/02-electric-field/02-efl-field-lines.md
source_hash: "b6580e52"
translator: agent:e1ch02
reviewed_by: ""
---

Điện trường là một vectơ tại mỗi điểm của không gian, và không hình vẽ nào thể hiện được tất cả các vectơ đó. Các mũi tên của @fig:efl-point-field-grid cho điện trường tại một vài điểm, nhưng chúng chen chúc nhau ở gần điện tích và trở nên quá nhỏ để nhìn thấy ở xa điện tích. Faraday vẽ điện trường theo một cách thứ hai, bằng các đường. Một bản đồ các đường cho hướng của điện trường ở mọi nơi cùng một lúc, và với thêm một quy tắc, nó cho cả độ mạnh của điện trường.

## Các quy tắc của đường sức

::: definition def:efl-field-line (Đường sức điện)
Một **đường sức điện** là một đường cong có hướng của điện trường tại mỗi điểm của nó. Một mũi tên trên đường cho chiều của $\mathbf{E}$.
:::

Một [bản đồ đường sức điện]{.idx key="đường sức điện!bản đồ"} tuân theo các quy tắc sau.

1. Tại mỗi điểm, đường sức tiếp tuyến với $\mathbf{E}$. Lực tác dụng lên một điện tích dương tại điểm đó nằm dọc theo đường sức, theo chiều của mũi tên.
2. Các đường sức bắt đầu trên các điện tích dương và kết thúc trên các điện tích âm. Khi điện tích tổng khác không, các đường thừa bắt đầu hoặc kết thúc ở rất xa.
3. Số đường sức bắt đầu hoặc kết thúc trên một điện tích tỉ lệ với độ lớn của điện tích đó.
4. Ở chỗ các đường sức sít nhau, điện trường mạnh, và ở chỗ chúng thưa nhau, điện trường yếu.
5. Hai đường sức không bao giờ cắt nhau. Tại mỗi điểm, điện trường có một hướng, nên chỉ một đường sức đi qua được điểm đó. Ngoại lệ duy nhất là một điểm có $\mathbf{E} = 0$, tại đó điện trường không có hướng.

Các đường sức trong chương này được tính, không phải vẽ bằng mắt. Từ một điểm gần một điện tích, máy tính đi một bước nhỏ $\mathrm{d}s$ theo hướng của điện trường, tính điện trường tại điểm mới, rồi đi bước tiếp theo:
$$ \frac{\mathrm{d}\mathbf{r}}{\mathrm{d}s} = \frac{\mathbf{E}(\mathbf{r})}{\lvert\mathbf{E}(\mathbf{r})\rvert} , $$ {#eq:efl-line-ode}
trong đó $s$ là độ dài đo dọc theo đường. Đây là một phương trình vi phân thường cho đường cong $\mathbf{r}(s)$, và các hình giải nó bằng phương pháp Runge-Kutta bậc bốn của math3:N1, Chương 17, với các bước dài khoảng một phần trăm khoảng cách giữa các điện tích. Mỗi bản đồ bắt đầu các đường trên một đường tròn nhỏ quanh mỗi điện tích dương, cách đều nhau theo góc, với số đường tỉ lệ với điện tích. Một đường dừng lại khi nó tới một điện tích âm hoặc đi ra rất xa bên ngoài hình. Khi điện tích tổng là âm, chương trình còn bắt đầu các đường trên các điện tích âm và đi ngược lại, ngược chiều điện trường. Chương trình `sims/E1/fieldlines` tính các đường của các bản đồ trong mục này theo cùng cách đó. Nó còn kiểm tra mỗi đường kết thúc ở đâu và kiểm tra rằng không có hai đường nào cắt nhau. Với $+2q$ và $-q$ và 12 đường cho mỗi đơn vị điện tích, 12 trong 24 đường từ $+2q$ kết thúc trên $-q$, còn 12 đường kia đi ra rất xa.

## Bản đồ của một, hai và bốn điện tích

Điện trường của một điện tích hướng thẳng ra xa nó hoặc hướng thẳng vào nó, nên các đường sức của nó là đường thẳng (@fig:efl-lines-one). Trong không gian, chúng đi ra đều theo mọi hướng, như các gai của một con nhím biển. Trang giấy chỉ cho các đường nằm trong một mặt phẳng đi qua điện tích.

::: figure fig:efl-lines-one {fig=e1-02-lines-one width=0.9}
Các đường sức điện của (a) một điện tích dương và (b) một điện tích âm. Các đường là đường thẳng và phân bố đều theo góc; chúng đi ra từ $+q$ và đi vào $-q$.
:::

Hai điện tích có cùng độ lớn và trái dấu cho dạng đường sức của @fig:efl-lines-dipole. Mọi đường đi ra từ $+q$ đều kết thúc trên $-q$. Các đường đi ra từ $+q$ về phía $-q$ thì ngắn và sít nhau: điện trường giữa hai điện tích mạnh, như @ex:efl-midway đã tìm thấy. Các đường đi ra từ $+q$ ở phía bên kia tạo thành những vòng rộng, và một số đường đi ra ngoài hình trước khi quay về $-q$.

::: figure fig:efl-lines-dipole {fig=e1-02-lines-dipole width=0.8}
Các đường sức điện của $+q$ và $-q$. Tất cả 16 đường đi ra từ $+q$ đều kết thúc trên $-q$. Giữa hai điện tích, các đường dày và điện trường mạnh.
:::

Hai điện tích dương bằng nhau cho một dạng khác (@fig:efl-lines-like). Không có đường nào đi từ điện tích này sang điện tích kia. Các đường ở giữa hai điện tích rẽ ra xa nhau, và điện trường bằng không tại trung điểm, nơi điện trường của hai điện tích có cùng độ lớn và ngược chiều. Các đường của hình mở đầu (@fig:efl-opening) cho một sự pha trộn của cả hai dạng. Ở xa cặp điện tích, tại những khoảng cách lớn hơn nhiều so với khoảng cách giữa hai điện tích, các đường lại thẳng, và bản đồ giống bản đồ của một điện tích $+q$, tức là điện tích tổng.

::: figure fig:efl-lines-like {fig=e1-02-lines-like width=0.8}
Các đường sức điện của hai điện tích dương bằng nhau. Không có đường nào nối hai điện tích. Tại vòng tròn rỗng ở giữa hai điện tích, điện trường bằng không. Các đường đi ra từ hai điện tích về phía nhau rẽ ra xa điểm đó, lên trên và xuống dưới.
:::

Với nhiều điện tích hơn, các bản đồ phong phú hơn, nhưng các quy tắc vẫn như cũ. @fig:efl-lines-square đặt bốn điện tích tại bốn đỉnh của một hình vuông. Khi cả bốn điện tích đều dương, điện trường tại tâm bằng không do tính đối xứng, và các đường rẽ ra xa tâm. Khi dấu của các điện tích xen kẽ nhau, các đường đi từ mỗi điện tích dương tới hai điện tích âm kề nó, và ở xa hình vuông, điện trường giảm nhanh hơn điện trường của một điện tích, vì tổng bốn điện tích bằng không và điện trường của chúng gần như triệt tiêu nhau.

::: figure fig:efl-lines-square {fig=e1-02-lines-square width=0.8}
Bốn điện tích tại bốn đỉnh của một hình vuông. (a) Bốn điện tích dương bằng nhau: điện trường tại tâm bằng không. (b) Các điện tích có dấu xen kẽ: mỗi đường đi từ một điện tích dương tới một trong hai điện tích âm kề nó.
:::

@fig:efl-lines-near-line đặt một điện tích dương phía trên một đường dài mang điện tích âm. Ở gần điện tích điểm, các đường gần như thẳng, như với một điện tích đứng riêng. Ở xa hơn, chúng cong xuống và kết thúc trên đường điện tích. Ở xa dọc theo đường điện tích, cách xa điện tích điểm, các đường đi tới đường điện tích theo phương vuông góc, từ phía trên và từ phía dưới, như với một đường điện tích dài đứng riêng (@sec:efl-continuous).

::: figure fig:efl-lines-near-line {fig=e1-02-lines-near-line width=0.8}
Một điện tích điểm dương phía trên một đường dài mang điện tích âm, mà chương trình mô hình hóa bằng một đoạn thẳng tích điện đều. Các đường đi ra từ $+q$ cong xuống và kết thúc trên đường điện tích. Ở xa hơn dọc theo đường điện tích, các đường đi tới nó theo phương vuông góc, từ phía trên và từ phía dưới.
:::

## Số đường sức đo điện trường

Quy tắc 4 không chỉ là một hình ảnh. Đặt một điện tích $q$ tại tâm của một mặt cầu bán kính $r$, và vẽ $N$ đường đi ra từ nó đều theo mọi hướng trong không gian. Cả $N$ đường đều cắt mặt cầu, có diện tích $4\pi r^2$. Số đường trên một đơn vị diện tích của mặt cầu là
$$ \frac{N}{4\pi r^2} . $$
Số này giảm theo $1/r^2$, giống như điện trường $E = kq/r^2$. Một mặt cầu có bán kính gấp đôi có diện tích gấp bốn, và vẫn những đường đó cắt nó (@fig:efl-line-density). Vậy [mật độ các đường]{.idx key="đường sức điện!mật độ"}, đếm trên một diện tích nhỏ vuông góc với chúng, tỉ lệ với độ mạnh của điện trường. Với $N$ tỉ lệ với $q$ (quy tắc 3), mật độ bằng $E$ nhân với một hằng số như nhau cho mọi điện tích.

::: figure fig:efl-line-density {fig=e1-02-line-density width=0.8}
Vẫn những đường sức của một điện tích $q$ cắt một mặt cầu bán kính $r$ và một mặt cầu bán kính $2r$. Một hình nón các đường cắt diện tích $A$ trên mặt cầu trong thì cắt diện tích $4A$ trên mặt cầu ngoài. Mật độ các đường giảm 4 lần, như điện trường.
:::

Cách đếm này đúng với mọi tập hợp điện tích, vì điện trường của mỗi điện tích giảm theo $1/r^2$ và các điện trường cộng lại. Đó là điểm khởi đầu của định luật Gauss ở Chương 3: số đường đi ra khỏi một mặt kín, trừ đi số đường đi vào mặt đó, đo điện tích bên trong. Bạn đã có thể dùng nó để đọc một bản đồ. Trong @fig:efl-opening, 24 đường đi ra từ $+2q$ và 12 đường kết thúc trên $-q$. Mười hai đường của điện tích tổng $+q$ đi ra rất xa, như quy tắc 2 nói.

::: check chk:efl-lines
1. Một đường sức điện có thể bắt đầu trên một điện tích âm không?
2. Trong một bản đồ, 30 đường đi ra từ một điện tích $A$ và 10 đường kết thúc trên một điện tích $B$. Mọi đường của $A$ không kết thúc trên $B$ đều đi ra rất xa. Dấu của $A$ và $B$ là gì, và $q_A/q_B$ bằng bao nhiêu?
3. Vì sao hai đường sức điện không thể cắt nhau tại một điểm có $\mathbf{E} \neq 0$?
4. Ở xa cặp điện tích $+3q$ và $-q$, bản đồ đường sức trông như thế nào?
:::

## Khi nào đường sức không còn đúng

Đường sức điện là một hình ảnh tốt, nhưng là một hình ảnh có giới hạn.

- Một bản đồ trên giấy cho các đường trong một mặt phẳng. Trong không gian, các đường của một điện tích điểm trải ra trên một mặt cầu, và mật độ của chúng giảm theo $1/r^2$. Trong mặt phẳng của trang giấy, cũng những đường đó trải ra trên một đường tròn, và mật độ của chúng trên trang giấy giảm theo $1/r$. Vậy mật độ trên trang giấy cho biết chỗ nào điện trường mạnh và chỗ nào yếu, nhưng không theo đúng hệ số. Trong @fig:efl-opening, con số 12 đường trên $-q$ vẫn đúng. Các đường kết thúc trên $-q$ rời $+2q$ theo những hướng lệch dưới $90^\circ$ so với hướng về phía $-q$: đó là một nửa số hướng trong mặt phẳng, và cũng là một nửa số hướng trong không gian. Trong các bản đồ khác, số đường trong mặt phẳng và trong không gian khác nhau.
- Một đường sức điện không phải là quỹ đạo của một điện tích. Một điện tích đứng yên bắt đầu chuyển động dọc theo đường sức đi qua vị trí của nó, vì gia tốc của nó có hướng của $\mathbf{E}$. Khi nó đã chuyển động, vận tốc của nó hướng dọc theo quỹ đạo, và lực làm cong quỹ đạo. Ở chỗ đường sức cong, điện tích rời khỏi đường sức. @sec:efl-motion xét chuyển động đó.
- Điện trường có cả ở giữa các đường sức. Một bản đồ 12 đường và một bản đồ 24 đường cho cùng một điện trường. Số đường là lựa chọn của người vẽ.
- Tại một điểm có $\mathbf{E} = 0$, như trung điểm của @fig:efl-lines-like, điện trường không có hướng, và các đường có thể gặp nhau tại đó.
