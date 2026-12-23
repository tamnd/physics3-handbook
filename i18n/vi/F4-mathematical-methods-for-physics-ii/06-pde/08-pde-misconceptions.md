---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/06-pde/08-pde-misconceptions.md
source_hash: "24b06631"
translator: agent
reviewed_by: ""
---

Ba phương trình của chương này trông giống nhau trên giấy, còn mắt thì quen với chuyển động có tốc độ. Từ đó nảy ra sáu ý sai phổ biến, và mỗi ý dưới đây đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:pde-heat-speed (Nhiệt chảy với một tốc độ)
Phương trình khuếch tán không có tốc độ nào, chỉ có $D$ theo \unit{m^2/s} (@sec:pde-diffusion). Lan qua độ dài $L$ mất thời gian cỡ $L^2/D$, nên tầm với tăng theo $\sqrt{t}$ và chậm dần khi lớn lên. Lượng thả tại một điểm ở @sec:pde-spreading tới mọi khoảng cách ngay lập tức, dù ở xa lượng ấy cực nhỏ. Các đỉnh của sóng theo năm trong lòng đất đi xuống khoảng \qty{7}{cm} mỗi ngày. Chúng là một hình mẫu do các mùa duy trì, và tắt hẳn trong vài lần độ sâu thấm nhiệt.
:::

::: misconception mis:pde-same-motion (Phương trình sóng và phương trình khuếch tán cho cùng một kiểu chuyển động)
Cả hai đều có đạo hàm bậc hai theo không gian, nhưng phương trình sóng có đạo hàm bậc hai theo thời gian, còn phương trình khuếch tán có đạo hàm bậc nhất (@sec:pde-wave). Chỗ lồi trên sợi dây tách thành hai nửa giữ nguyên hình dạng và chạy xa nhau với tốc độ $c$. Cũng chỗ lồi ấy trên thanh đồng thì đứng yên tại chỗ, rộng ra và thấp xuống. Sóng giữ năng lượng của nó, còn khuếch tán chỉ làm trơn.
:::

::: misconception mis:pde-steady-still (Trạng thái dừng nghĩa là không có gì chuyển động)
Ở trạng thái dừng phân bố không đổi, nhưng thông lượng không nhất thiết bằng không (@sec:pde-laplace). Bức tường gạch giữa \qty{20}{°C} và \qty{5}{°C} mất \qty{54}{W/m^2} chừng nào hai nhiệt độ ấy còn được giữ. Mỗi lát chuyển đi lượng nhiệt mà nó nhận được, nên nhiệt độ của nó giữ nguyên. Chỉ nhiệt độ đều khắp mới không có thông lượng.
:::

::: misconception mis:pde-any-condition (Điều kiện biên nào cũng cho một đáp số)
Dữ kiện phải hợp với phương trình (@sec:pde-conditions). Phương trình nhiệt cần một điều kiện đầu, phương trình sóng cần hai, và thừa hay thiếu đều làm hỏng đáp số. Khi chỉ có thông lượng trên mọi cạnh, nghiệm dừng chỉ tồn tại nếu các thông lượng cân bằng, và ngay cả khi đó vẫn cộng thêm được một hằng số bất kì. Phương trình nhiệt chạy ngược từ một phân bố đo được làm mọi gợn nhỏ lớn lên, nên dữ kiện không xác định được đáp số hữu ích nào.
:::

::: misconception mis:pde-finer-grid (Lưới mịn hơn theo không gian không bao giờ có hại)
Với phương pháp hiện, bước thời gian phải thoả $D\,\Delta t/h^2 \le 1/2$ (@sec:pde-grids). Giảm khoảng cách một nửa mà giữ nguyên bước, $r$ tăng gấp bốn, nên một lần chạy ổn định có thể bùng nổ. Để giữ ổn định, bước phải giảm bốn lần, và lần chạy một chiều khi đó tốn gấp tám lần. Trên tấm phẳng, phương pháp Jacobi cần số lượt quét gấp bốn khi khoảng cách giảm một nửa.
:::

::: misconception mis:pde-scale-free (Khuếch tán nhanh như nhau ở kích thước nhỏ và lớn)
Thời gian tăng theo bình phương độ dài (@sec:pde-diffusion). Oxy đi qua một tế bào \qty{10}{\mu m} trong nước mất khoảng \qty{24}{ms}, nhưng sẽ cần bảy năm rưỡi để đi qua \qty{1}{m}. Thuốc nhuộm của bài thực hành lan tới độ rộng \qty{14.4}{mm} trong ba ngày, và phải mười hai ngày mới tới gấp đôi độ rộng ấy (@sec:pde-dye-lab). Vì thế động vật lớn phải bơm máu, và cốc nước được khuấy thì hoà đều trong vài giây.
:::
