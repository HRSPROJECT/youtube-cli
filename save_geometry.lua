-- MPV Lua script to save window geometry
-- Saves window position and size to a file when changed

local utils = require 'mp.utils'
local geometry_file = os.getenv("HOME") .. "/.yt-cli/player_geometry.txt"

local function save_geometry()
    local width = mp.get_property("width")
    local height = mp.get_property("height")
    local x = mp.get_property("window-position-x")
    local y = mp.get_property("window-position-y")
    
    if width and height and x and y then
        local geometry = string.format("%sx%s+%s+%s", width, height, x, y)
        local file = io.open(geometry_file, "w")
        if file then
            file:write(geometry)
            file:close()
        end
    end
end

-- Save geometry when window is moved or resized
mp.observe_property("window-position-x", "number", save_geometry)
mp.observe_property("window-position-y", "number", save_geometry)
mp.observe_property("width", "number", save_geometry)
mp.observe_property("height", "number", save_geometry)

-- Also save on shutdown
mp.register_event("shutdown", save_geometry)
