using Microsoft.JSInterop;

namespace ToolRentalSystem.Web.Services;

// Login de demostración (solo en el navegador). No protege la API.
public class AuthService(IJSRuntime js)
{
    private const string Key = "usuarioActivo";

    public async Task<bool> LoginAsync(string usuario, string clave)
    {
        if (usuario != "admin" || clave != "Admin123!") return false;
        await js.InvokeVoidAsync("sessionStorage.setItem", Key, usuario);
        return true;
    }

    public async Task<bool> EstaAutenticadoAsync() =>
        await js.InvokeAsync<string?>("sessionStorage.getItem", Key) != null;

    public async Task LogoutAsync() =>
        await js.InvokeVoidAsync("sessionStorage.removeItem", Key);
}
